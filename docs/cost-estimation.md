# Cost Estimation

All prices are for us-east-1 (N. Virginia) as of 2024. Actual costs vary by usage.

## Dev Environment (~10k requests/month)

| Service         | Unit Price                  | Est. Monthly Usage     | Est. Cost |
|-----------------|-----------------------------|------------------------|-----------|
| API Gateway     | $3.50 per million requests  | 10,000 requests        | $0.04     |
| Lambda          | $0.20 per million invocations + $0.0000166667/GB-s | 10,000 × 256MB × 0.1s | $0.04 |
| DynamoDB        | $1.25 per million reads     | 30,000 reads           | $0.04     |
| CloudWatch Logs | $0.50 per GB ingested       | ~50 MB                 | $0.03     |
| SQS             | $0.40 per million requests  | < 100 messages         | ~$0.00    |
| X-Ray           | $5.00 per million traces    | 10,000 traces          | $0.05     |
| **Total**       |                             |                        | **~$0.20**|

## Staging Environment (~100k requests/month)

| Service         | Est. Monthly Cost |
|-----------------|-------------------|
| API Gateway     | $0.35             |
| Lambda          | $0.50             |
| DynamoDB        | $0.40             |
| CloudWatch Logs | $0.25             |
| X-Ray           | $0.50             |
| **Total**       | **~$2.00**        |

## Production Environment (~1M requests/month)

| Service         | Est. Monthly Cost |
|-----------------|-------------------|
| API Gateway     | $3.50             |
| Lambda          | $5.00             |
| DynamoDB        | $4.50             |
| CloudWatch Logs | $2.50             |
| X-Ray (sampled) | $5.00             |
| **Total**       | **~$20.50**       |

## Cost Optimization Tips

1. **Lambda**: Right-size memory (use Lambda Power Tuning tool)
2. **DynamoDB**: Use on-demand for dev, provisioned + auto-scaling for prod
3. **X-Ray**: Use sampling rules to reduce trace volume in prod
4. **CloudWatch**: Set log retention (don't keep logs forever)
5. **API Gateway**: Consider HTTP API instead of REST API (67% cheaper)
