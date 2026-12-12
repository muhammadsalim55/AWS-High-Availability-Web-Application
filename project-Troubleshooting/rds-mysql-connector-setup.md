RDS MySQL Connector Setup – Troubleshooting

Problem

The Python application required MySQL Connector to communicate with Amazon RDS MySQL.

However:

- "pip" and "ensurepip" were unavailable in the EC2 environment.
- The EC2 instances were deployed in private subnets.
- No NAT Gateway was configured, so the private subnets did not have direct internet access.
- The connector could not be downloaded directly from the internet through the EC2 instance.

Solution

We used Amazon S3 and an S3 Gateway VPC Endpoint to transfer the MySQL Connector package to the private EC2 instance without requiring a NAT Gateway or direct internet access.

Steps Performed

1. Downloaded the MySQL Connector wheel package.
2. Uploaded the wheel file to an Amazon S3 bucket.
3. Configured an S3 Gateway VPC Endpoint and associated it with the private route table.
4. Accessed the S3 bucket from the private EC2 instance through the Gateway Endpoint.
5. Downloaded the wheel package to the EC2 instance.
6. Extracted the connector into the application directory: "webapp/libs".
7. Configured the Python application to use the local connector library.

Final Result

- MySQL Connector was successfully made available to the Python application.
- The application successfully connected to Amazon RDS MySQL.
- Database operations were tested successfully.

Key Learning

Learned how to transfer Python dependencies to private EC2 instances using Amazon S3 and an S3 Gateway VPC Endpoint without requiring a NAT Gateway or direct internet access.