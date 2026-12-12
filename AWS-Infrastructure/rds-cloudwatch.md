Amazon RDS MySQL and CloudWatch Monitoring

1. Amazon RDS MySQL

- DB Instance Identifier: database-1
- Database Engine: MySQL
- Instance Class: db.t3.micro
- Deployment: Single-AZ
- Public Access: Disabled
- Database Name: webapp_db
- DB Subnet Group: RDS-Subnet-Group
- Security Group: rds-security-group
- Database Port: 3306

2. RDS Connectivity

- RDS deployed in private subnets.
- RDS Endpoint used for application connectivity.
- Database Port: 3306
- Python application connects to RDS MySQL.
- Database credentials provided through environment variables.
- Database access controlled through Security Groups.
- Application-to-database communication secured within the VPC.

RDS Endpoint:

<RDS_ENDPOINT>

3. Database Configuration

- Database Name: webapp_db
- Table Name: notes
- Primary Key: id
- Server Name: server_name
- Message: message
- Timestamp: created_at

Application Integration

- Python application connected to RDS MySQL.
- Application retrieves messages from the database.
- Users can submit new messages through the web application.
- Messages are stored in the RDS database.
- Data is displayed on the application webpage.

4. Amazon CloudWatch Monitoring

- CloudWatch used for AWS infrastructure monitoring.
- EC2 instance metrics monitored.
- CPU Utilization monitored.
- CloudWatch Alarms configured.
- Alarm thresholds configured for monitoring.
- Alarm functionality tested.

5. Testing Results

- Verified successful Python application connection to RDS MySQL.
- Confirmed database messages could be saved and retrieved.
- Verified database connectivity from EC2 instances.
- Confirmed CloudWatch metrics were available.
- Tested CloudWatch alarm functionality.

6. Security

- RDS deployed without public access.
- Database access restricted through RDS-Database-SG.
- MySQL Port 3306 allowed from App-SG.
- Database credentials kept outside application source code.
- Private database connectivity maintained within the VPC.