# Visual Serverless Application with AWS Infrastructure Composer

A complete serverless application built using AWS Application Composer (formerly Infrastructure Composer), demonstrating best practices for building and deploying serverless architectures on AWS.

## Architecture

This solution deploys a complete serverless application architecture:

- **API Gateway**: REST API with CORS support and X-Ray tracing
- **Lambda Function**: Python runtime for user CRUD operations
- **DynamoDB Table**: NoSQL database with encryption and point-in-time recovery
- **SQS Dead Letter Queue**: Error handling for failed Lambda invocations
- **CloudWatch Log Group**: Centralized logging with retention policies
- **IAM Roles**: Least privilege access policies for all services

## Infrastructure as Code Implementations

- **CloudFormation**: AWS native IaC (YAML)
- **CDK TypeScript**: AWS Cloud Development Kit (TypeScript)
- **CDK Python**: AWS Cloud Development Kit (Python)
- **Terraform**: Multi-cloud infrastructure as code

## Prerequisites

- AWS CLI v2
- Node.js 18+ (CDK TypeScript)
- Python 3.9+ (CDK Python)
- Terraform 1.5+

## Quick Start

See implementation-specific READMEs in each subdirectory.

## License

MIT
