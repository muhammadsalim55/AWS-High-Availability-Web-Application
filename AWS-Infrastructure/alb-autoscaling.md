Application Load Balancer and Auto Scaling Configuration

Application Load Balancer (ALB)

- Name: WebApp-ALB
- Scheme: Internet-facing
- Load Balancer Type: Application Load Balancer
- Listener: HTTP (Port 80)
- Availability: Two Public Subnets
- Security Group: ALB-security-group

Target Group

- Name: Web-App-TG
- Target Type: Instances
- Protocol: HTTP
- Port: 5000
- Health Check Path: /health
- Success Code: 200

Health Checks

- Health checks configured for both EC2 instances.
- Application responds with HTTP 200 on "/health".
- Unhealthy instances are detected by the Target Group.

Launch Template

- Custom AMI used.
- Instance Type: t3.micro
- Security Group: App-security-group
- IAM Instance Profile: WebApp-EC2-Role

Auto Scaling Group

- Minimum Capacity: 2
- Desired Capacity: 2
- Maximum Capacity: 4
- Deployment: Two Private Subnets
- Target Group: Web-App-TG
- Health Check Type: ELB
- Health Check Grace Period: 300 Seconds

Scaling Policy

- Policy Type: Target Tracking Scaling
- Metric: Average CPU Utilization
- Target Value: 50%

Testing Results

- Verified application access through ALB.
- Confirmed both EC2 instances passed health checks.
- Terminated an EC2 instance to test automatic replacement.
- Verified that Auto Scaling launched a replacement instance.