# Troubleshooting Guide

## Common Issues

### CloudFormation: `ROLLBACK_COMPLETE` on first deploy

**Cause**: Usually an IAM permission issue or resource limit.

**Fix**:
```bash
# View the failure reason
aws cloudformation describe-stack-events \
  --stack-name visual-serverless-app-stack \
  --query 'StackEvents[?ResourceStatus==`CREATE_FAILED`].[ResourceType,ResourceStatusReason]' \
  --output table

# Delete the rolled-back stack before retrying
aws cloudformation delete-stack --stack-name visual-serverless-app-stack
aws cloudformation wait stack-delete-complete --stack-name visual-serverless-app-stack
```

### Lambda: `Task timed out after 30.00 seconds`

**Cause**: DynamoDB cold start or large scan on a big table.

**Fix**:
1. Increase Lambda timeout in parameters (max 15 min)
2. Add a DynamoDB GSI to avoid full table scans
3. Enable DynamoDB DAX for caching

### API Gateway: `502 Bad Gateway`

**Cause**: Lambda returned a malformed response (missing `statusCode`).

**Fix**: Check CloudWatch Logs for the Lambda error:
```bash
aws logs tail /aws/lambda/VisualServerlessApp-UsersFunction-dev --follow
```

### Terraform: `Error acquiring state lock`

**Cause**: A previous `terraform apply` was interrupted.

**Fix**:
```bash
terraform force-unlock <LOCK_ID>
```
Find the lock ID in the error message.

### CDK: `CDKToolkit stack not found`

**Cause**: CDK bootstrap hasn't been run in this account/region.

**Fix**:
```bash
cdk bootstrap aws://ACCOUNT_ID/REGION
```

### Lambda: `AccessDeniedException` on DynamoDB

**Cause**: Lambda IAM role missing DynamoDB permissions.

**Fix**:
```bash
# Check the function's role
aws lambda get-function-configuration \
  --function-name VisualServerlessApp-UsersFunction-dev \
  --query 'Role'

# Attach the managed policy (or update IaC and redeploy)
aws iam attach-role-policy \
  --role-name <ROLE_NAME> \
  --policy-arn arn:aws:iam::aws:policy/AmazonDynamoDBFullAccess
```

## Useful AWS CLI Commands

```bash
# Tail Lambda logs live
aws logs tail /aws/lambda/YOUR_FUNCTION --follow

# Get API Gateway endpoint
aws apigateway get-rest-apis --query 'items[?name==`VisualServerlessApp`].id' --output text

# Check DynamoDB table status
aws dynamodb describe-table --table-name users-dev --query 'Table.TableStatus'

# Invoke Lambda directly (bypass API Gateway)
aws lambda invoke \
  --function-name VisualServerlessApp-UsersFunction-dev \
  --payload '{"httpMethod":"GET","path":"/users","pathParameters":null,"body":null}' \
  --cli-binary-format raw-in-base64-out \
  response.json && cat response.json
```
