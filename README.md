AWS Highly Available Web Application

A highly available and scalable web application deployed on AWS using EC2, Application Load Balancer, Auto Scaling, RDS MySQL, and other AWS services.

Architecture Diagram

![AWS Architecture Diagram](Project-Architecture/architecture-diagram.jpeg)

Architecture

Internet
              |
             ALB
              |
         Target Group
              |
      Auto Scaling Group
          /       \
        EC2-1    EC2-2
          \       /
           RDS MySQL

        CloudWatch
        Monitoring


Project Overview

This project demonstrates the deployment of a highly available web application on AWS. The application runs on multiple EC2 instances across two Availability Zones, with an Application Load Balancer distributing incoming traffic. Amazon RDS MySQL provides database services, while AWS Auto Scaling maintains application availability.

Project Objectives

- Deploy a highly available web application across multiple Availability Zones.
- Implement load balancing and automatic instance replacement.
- Configure a private and secure AWS network environment.
- Connect the Python application to an Amazon RDS MySQL database.
- Implement monitoring and alerting using Amazon CloudWatch.

AWS Services Used

- VPC
- EC2
- S3
- RDS (MySQL)
- IAM
- SSM
- CloudWatch
- Application Load Balancer (ALB)
- Auto Scaling Group (ASG)
- Target Group
- Security Groups
- Internet Gateway (IGW)
- VPC Interface Endpoints
- S3 Gateway Endpoint
- Public Subnets
- Private Subnets
- Route Tables
- Launch Template
- AMI
- RDS Subnet Group
- CloudWatch Metrics
- CloudWatch Alarms

Key Features

- High availability across two Availability Zones.
- Automatic traffic distribution through an Application Load Balancer.
- Automatic EC2 instance replacement using Auto Scaling.
- Private EC2 instances and database configuration.
- Secure application-to-database connectivity.
- Private access to AWS services through VPC Endpoints.
- Resource monitoring and CloudWatch alarms.

Testing Results

- Verified application accessibility through the Application Load Balancer.
- Confirmed successful communication between the Python application and RDS MySQL.
- Verified that both EC2 instances passed target group health checks.
- Tested automatic EC2 instance replacement after terminating an instance.
- Confirmed private S3 connectivity through the Gateway Endpoint.
- Verified CloudWatch metrics and alarm functionality.

Learning Outcomes

Through this project, I gained practical experience in:

- Designing and configuring AWS VPC networking.
- Deploying highly available applications across multiple Availability Zones.
- Configuring Application Load Balancer and Auto Scaling.
- Integrating Python applications with Amazon RDS MySQL.
- Implementing IAM roles and secure instance access.
- Configuring VPC Endpoints for private AWS connectivity.
- Monitoring AWS infrastructure using CloudWatch.
- Understanding real-world cloud infrastructure deployment.