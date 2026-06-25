# Lambda Function

Python 3.11 Lambda function implementing the Users CRUD API.

## Files

| File              | Description                                        |
|-------------------|----------------------------------------------------|
| `handler.py`      | Main Lambda entry point, HTTP routing              |
| `db.py`           | DynamoDB data access layer (UsersRepository)       |
| `errors.py`       | Custom exceptions and validation utilities         |
| `test_handler.py` | Pytest unit tests                                  |
| `requirements.txt`| Runtime dependencies                               |
| `requirements-dev.txt` | Dev/test dependencies                        |

## Environment Variables

| Variable          | Required | Description              |
|-------------------|----------|--------------------------|
| `DYNAMODB_TABLE`  | Yes      | DynamoDB table name      |

## Running Tests

```bash
pip install -r requirements-dev.txt
pytest test_handler.py -v
```

## Runtime Configuration

- **Runtime**: Python 3.11
- **Handler**: `handler.lambda_handler`
- **Memory**: 256 MB
- **Timeout**: 30 seconds
- **Tracing**: X-Ray Active

## Error Handling

The handler uses typed exceptions for clean error responses:
- `ValidationError` → HTTP 400
- `UserNotFoundError` → HTTP 404
- `DatabaseError` → HTTP 500
- Uncaught exceptions → HTTP 500 (with full stack trace in logs)
