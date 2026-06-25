# IAM Policies and Security

## Lambda Execution Role

The Lambda function is granted the minimum permissions required to operate.

### DynamoDB Permissions
```json
{
  "Effect": "Allow",
  "Action": [
    "dynamodb:GetItem",
    "dynamodb:PutItem",
    "dynamodb:UpdateItem",
    "dynamodb:DeleteItem",
    "dynamodb:Scan",
    "dynamodb:Query"
  ],
  "Resource": "arn:aws:dynamodb:*:*:table/UsersTable-*"
}
```

### CloudWatch Logs Permissions
```json
{
  "Effect": "Allow",
  "Action": [
    "logs:CreateLogGroup",
    "logs:CreateLogStream",
    "logs:PutLogEvents"
  ],
  "Resource": "arn:aws:logs:*:*:*"
}
```

### SQS (DLQ) Permissions
```json
{
  "Effect": "Allow",
  "Action": ["sqs:SendMessage"],
  "Resource": "arn:aws:sqs:*:*:UsersDeadLetterQueue-*"
}
```

### X-Ray Permissions
```json
{
  "Effect": "Allow",
  "Action": [
    "xray:PutTraceSegments",
    "xray:PutTelemetryRecords"
  ],
  "Resource": "*"
}
```

## API Gateway Role

API Gateway is granted permission to invoke the Lambda function only.

## Security Best Practices Implemented

1. **Least Privilege**: Each role grants only the minimum permissions needed
2. **Resource Scoping**: ARNs are scoped to specific table/queue names
3. **No Wildcard Actions**: Explicit action lists rather than `dynamodb:*`
4. **Encryption at Rest**: DynamoDB uses AWS KMS encryption
5. **HTTPS Only**: API Gateway enforces HTTPS
6. **X-Ray Tracing**: Full request tracing for auditability
7. **CloudWatch Logs**: All Lambda invocations logged with retention
