EC2, IAM and Systems Manager Configuration

EC2 Instances

- Instance 1: WebApp-ec2-1
- Instance 2: WebApp-ec2-2
- Instance Type: t3.micro
- Operating System: Ubuntu Linux
- Deployment: Private Subnets
- Availability: Two Availability Zones
- Public IP Address: Not Assigned
- Application Port: 5000

EC2 Application Configuration

- Python Web Application deployed on both EC2 instances.
- Application listens on port 5000.
- Application connects to Amazon RDS MySQL.
- Application files stored in "/home/ssm-user/webapp".
- Health Check Endpoint: "/health"

IAM Role

- Role Name: WebApp-EC2-Role
- Attached to EC2 instances.

IAM Policies

- AmazonSSMManagedInstanceCore
- AmazonS3ReadOnlyAccess

AWS Systems Manager

- Used Session Manager to access private EC2 instances.
- No SSH access or public IP required.
- SSM Interface Endpoints configured in the VPC.
- Secure management of private EC2 instances.

Custom AMI

- Created a custom Amazon Machine Image (AMI).
- Used the custom AMI in the Launch Template.
- Application configuration included in the image.

Security

- EC2 instances deployed in private subnets.
- No public IP addresses assigned.
- Application traffic received through the Application Load Balancer.
- Database connectivity restricted through Security Groups.
