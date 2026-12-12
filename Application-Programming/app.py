from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs
import mysql.connector
import os
import html

SERVER_NAME = os.getenv("SERVER_NAME", "WebServer-1")

def get_db():
return mysql.connector.connect(
host=os.environ["DB_HOST"],
user=os.environ["DB_USER"],
password=os.environ["DB_PASSWORD"],
database="webapp_db",
port=3306
)

class MyHandler(BaseHTTPRequestHandler):

def do_GET(self):
    if self.path == "/health":
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Healthy")
        return

    if self.path == "/":
        try:
            conn = get_db()
            cur = conn.cursor()
            cur.execute(
                "SELECT server_name, message, created_at "
                "FROM notes ORDER BY id DESC"
            )
            records = cur.fetchall()
            cur.close()
            conn.close()

            rows = "".join(
                f"<tr><td>{html.escape(str(r[0]))}</td>"
                f"<td>{html.escape(str(r[1]))}</td>"
                f"<td>{html.escape(str(r[2]))}</td></tr>"
                for r in records
            )

            page = f"""
            <h1>Welcome to AWS Highly Available Web Application</h1>
            <h3>Application is Running!</h3>
            <h3>Server: {html.escape(SERVER_NAME)}</h3>
            <form method="POST">
                <input name="message" placeholder="Enter your message" required>
                <button type="submit">Save</button>
            </form>
            <h2>Messages from RDS Database</h2>
            <table border="1">
            <tr><th>Server</th><th>Message</th><th>Time</th></tr>
            {rows}
            </table>
            """

        except Exception:
            page = "Database connection failed. Please check configuration."

        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(page.encode())
        return

    self.send_response(404)
    self.end_headers()

def do_POST(self):
    length = int(self.headers.get("Content-Length", 0))
    data = parse_qs(self.rfile.read(length).decode())
    message = data.get("message", [""])[0].strip()

    if message:
        conn = get_db()
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO notes (server_name, message) VALUES (%s, %s)",
            (SERVER_NAME, message)
        )
        conn.commit()
        cur.close()
        conn.close()

    self.send_response(303)
    self.send_header("Location", "/")
    self.end_headers()

print(f"{SERVER_NAME} running on port 5000")
HTTPServer(("0.0.0.0", 5000), MyHandler).serve_forever()