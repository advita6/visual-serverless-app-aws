# Architecture Overview

## Serverless Architecture with AWS Application Composer

This project deploys a fully serverless REST API for user management, designed and visualized using AWS Application Composer.

## Component Diagram

```
Client
  │
  ▼
Amazon API Gateway (REST API)
  │  - Stage: dev/staging/prod
  │  - CORS enabled
  │  - X-Ray tracing
  │  - Request validation
  │
  ▼
AWS Lambda (Python 3.11)
  │  - Handler: handler.lambda_handler
  │  - Memory: 256MB
  │  - Timeout: 30s
  │  - X-Ray active tracing
  │  - Dead Letter Queue (SQS)
  │
  ├──────────────────────┐
  ▼                      ▼
Amazon DynamoDB          Amazon SQS (DLQ)
- Table: Users           - Failed invocations
- PK: userId (String)    - Retention: 14 days
- Encryption: AWS KMS    - Visibility: 300s
- PITR enabled
- TTL: expiresAt
```

## API Endpoints

| Method | Path          | Description              |
|--------|---------------|--------------------------|
| GET    | /users        | List all users           |
| GET    | /users/{id}   | Get user by ID           |
| POST   | /users        | Create new user          |
| PUT    | /users/{id}   | Update existing user     |
| DELETE | /users/{id}   | Delete user              |

## Security

- **IAM Roles**: Least privilege — Lambda has only the permissions it needs
- **API Gateway**: Can be extended with AWS Cognito or API keys
- **DynamoDB**: Encrypted at rest with AWS-managed KMS keys
- **VPC**: Lambda can be placed in a VPC for additional network isolation
- **CloudTrail**: All API calls are logged for audit

## Observability

- **X-Ray**: End-to-end distributed tracing across API Gateway and Lambda
- **CloudWatch Logs**: Lambda logs with configurable retention
- **CloudWatch Metrics**: Built-in metrics for all AWS services
- **Alarms**: Can be configured for error rates, latency, throttles

## Cost Estimation

For a typical dev workload (< 1M requests/month):

| Service       | Est. Monthly Cost |
|---------------|-------------------|
| API Gateway   | $3.50             |
| Lambda        | $0.20             |
| DynamoDB      | $1.25             |
| CloudWatch    | $0.50             |
| **Total**     | **~$5.45**        |
