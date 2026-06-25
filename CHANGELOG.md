# Changelog

All notable changes to this project are documented here.

Format follows [Keep a Changelog](https://keepachangelog.com/en/1.0.0/).

## [Unreleased]

### Planned
- Cognito authentication for API endpoints
- Pagination for list users endpoint
- CloudWatch Dashboard template
- Multi-region deployment support

## [1.0.0] - 2024-01-15

### Added
- Initial project setup with AWS Application Composer
- CloudFormation template for full serverless stack
- CDK TypeScript implementation
- CDK Python implementation
- Terraform implementation
- Lambda Python handler with CRUD operations (GET, POST, PUT, DELETE)
- Unit tests for Lambda handler
- GitHub Actions CI pipeline
- GitHub Actions deploy workflow
- CloudWatch Alarms template
- Comprehensive documentation (architecture, API reference, deployment guide)
- Bash deployment and destroy scripts
- .gitignore for all IaC tools

### Architecture
- API Gateway REST API with CORS and X-Ray
- Lambda function (Python 3.11, 256MB, 30s timeout)
- DynamoDB table with encryption and PITR
- SQS Dead Letter Queue for failed invocations
- CloudWatch Log Group with 30-day retention
- IAM roles with least-privilege policies
