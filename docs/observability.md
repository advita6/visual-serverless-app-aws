# Observability Guide

## X-Ray Tracing

X-Ray is enabled on both API Gateway and Lambda. Each request generates a trace spanning both services.

### Viewing Traces
```bash
# AWS Console: X-Ray → Traces → Service Map
# Or via CLI:
aws xray get-service-graph \
  --start-time $(date -d '1 hour ago' +%s) \
  --end-time $(date +%s)
```

### Adding Custom Segments in Lambda
```python
from aws_xray_sdk.core import xray_recorder

@xray_recorder.capture('dynamodb_get_user')
def get_user_from_db(user_id):
    return table.get_item(Key={'userId': user_id})
```

## CloudWatch Logs

Lambda logs are written to:
`/aws/lambda/VisualServerlessApp-UsersFunction-{stage}`

### Useful Log Insights Queries

**Error rate over time:**
```sql
fields @timestamp, @message
| filter @message like /ERROR/
| stats count() as errorCount by bin(5m)
| sort @timestamp desc
```

**Average Lambda duration:**
```sql
filter @type = "REPORT"
| stats avg(@duration), max(@duration), min(@duration) by bin(5m)
```

**Slow requests (>5s):**
```sql
filter @type = "REPORT" and @duration > 5000
| fields @requestId, @duration, @memorySize, @maxMemoryUsed
| sort @duration desc
| limit 20
```

## CloudWatch Metrics

Key metrics to monitor:

| Metric                         | Namespace        | Recommended Alarm |
|--------------------------------|------------------|-------------------|
| Lambda Errors                  | AWS/Lambda       | > 5 in 5 min      |
| Lambda Throttles               | AWS/Lambda       | > 10 in 1 min     |
| Lambda Duration (p95)          | AWS/Lambda       | > 25,000 ms       |
| API Gateway 5XXError           | AWS/ApiGateway   | > 10 in 5 min     |
| API Gateway IntegrationLatency | AWS/ApiGateway   | p99 > 3,000 ms    |
| DynamoDB SystemErrors          | AWS/DynamoDB     | > 0               |

## Dashboard (CloudWatch)

Create a dashboard showing all metrics in one view:
```bash
aws cloudwatch put-dashboard \
  --dashboard-name VisualServerlessApp \
  --dashboard-body file://docs/cw-dashboard.json
```

## Alerts via SNS

Deploy the `cloudformation/cloudwatch-alarms.yaml` stack to create alarms:
```bash
aws cloudformation deploy \
  --template-file cloudformation/cloudwatch-alarms.yaml \
  --stack-name serverless-app-alarms-dev \
  --parameter-overrides \
    Stage=dev \
    LambdaFunctionName=VisualServerlessApp-UsersFunction-dev \
    AlarmEmail=your@email.com
```
