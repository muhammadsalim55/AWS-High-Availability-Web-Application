VPC and Networking Configuration

VPC

- VPC Name: HA-WebApp-VPC
- IPv4 CIDR: 10.0.0.0/16
- AWS Region: ap-southeast-2 (Sydney)

Availability Zones

- Two Availability Zones

Subnets

Public Subnets

- Two Public Subnets across two Availability Zones.
- Used for the Application Load Balancer.

Private Subnets

- Two Private Subnets across two Availability Zones.
- Used for EC2 instances and private resources.

Internet Gateway

- Internet Gateway attached to the VPC.
- Public Route Table routes internet traffic through the Internet Gateway.

Route Tables

- Public Route Table: Default route to Internet Gateway.
- Private Route Table: Associated with private subnets.
- No NAT Gateway configured.

Security Groups

- ALB-SG: Allows inbound HTTP (Port 80) from the internet.
- App-SG: Allows inbound TCP (Port 5000) from ALB-SG.
- SSM-Endpoint-SG: Allows inbound HTTPS (Port 443) from App-SG.
- RDS-Database-SG: Allows inbound MySQL (Port 3306) from App-SG.

VPC Endpoints

Interface Endpoints

- com.amazonaws.ap-southeast-2.ssm
- com.amazonaws.ap-southeast-2.ssmmessages
- Private DNS enabled.
- Deployed in both private subnets.

Gateway Endpoint

- Amazon S3 Gateway Endpoint.
- Associated with the Private Route Table.

Network Security

- EC2 instances deployed without public IP addresses.
- RDS MySQL deployed in private subnets.
- Private resources accessed through AWS Systems Manager Session Manager.
- No NAT Gateway used.