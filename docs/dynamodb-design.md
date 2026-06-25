# DynamoDB Table Design

## Primary Table: Users

### Key Schema
- **Partition Key**: `userId` (String) — UUID v4 generated at creation

### Attributes

| Attribute   | Type   | Description                          |
|-------------|--------|--------------------------------------|
| `userId`    | S      | Primary key — UUID v4                |
| `name`      | S      | User display name                    |
| `email`     | S      | User email address                   |
| `createdAt` | S      | ISO 8601 timestamp of creation       |
| `updatedAt` | S      | ISO 8601 timestamp of last update    |
| `expiresAt` | N      | (Optional) Unix epoch for TTL expiry |

### Table Settings
- **Billing**: PAY_PER_REQUEST (dev) / PROVISIONED (prod)
- **Encryption**: AWS managed KMS key (SSE enabled)
- **PITR**: Point-in-time recovery enabled
- **TTL**: Attribute `expiresAt` (when set)

## Proposed GSI: EmailIndex

For efficient lookup by email without full-table scan:

```yaml
GlobalSecondaryIndexes:
  - IndexName: EmailIndex
    KeySchema:
      - AttributeName: email
        KeyType: HASH
    Projection:
      ProjectionType: ALL
```

Usage:
```python
table.query(
    IndexName='EmailIndex',
    KeyConditionExpression=Key('email').eq('user@example.com')
)
```

## Access Patterns

| Pattern                   | Operation    | Index         |
|---------------------------|--------------|---------------|
| Get user by ID            | GetItem      | Primary       |
| List all users            | Scan         | Primary       |
| Find user by email        | Query        | EmailIndex    |
| Create user               | PutItem      | Primary       |
| Update user attributes    | UpdateItem   | Primary       |
| Delete user               | DeleteItem   | Primary       |

## Backup Strategy

- **PITR**: Enabled — restore to any second in last 35 days
- **On-demand backups**: Create before major deployments
```bash
aws dynamodb create-backup \
  --table-name users-prod \
  --backup-name pre-deploy-$(date +%Y%m%d)
```
