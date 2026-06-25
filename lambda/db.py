"""DynamoDB data access layer for the Users table."""
import boto3
import logging
from boto3.dynamodb.conditions import Attr

logger = logging.getLogger(__name__)


class UsersRepository:
    """Repository class encapsulating DynamoDB operations for the Users table."""

    def __init__(self, table_name: str, region: str = None):
        kwargs = {'region_name': region} if region else {}
        self.dynamodb = boto3.resource('dynamodb', **kwargs)
        self.table = self.dynamodb.Table(table_name)

    def find_all(self, limit: int = 100) -> list:
        """Scan and return all users (up to limit)."""
        result = self.table.scan(Limit=limit)
        items = result['Items']
        while 'LastEvaluatedKey' in result and len(items) < limit:
            result = self.table.scan(
                Limit=limit - len(items),
                ExclusiveStartKey=result['LastEvaluatedKey']
            )
            items.extend(result['Items'])
        logger.info(f"Found {len(items)} users")
        return items

    def find_by_id(self, user_id: str) -> dict | None:
        """Retrieve a single user by userId."""
        result = self.table.get_item(Key={'userId': user_id})
        return result.get('Item')

    def find_by_email(self, email: str) -> dict | None:
        """Scan for a user matching a given email address."""
        result = self.table.scan(
            FilterExpression=Attr('email').eq(email),
            Limit=1
        )
        items = result.get('Items', [])
        return items[0] if items else None

    def create(self, item: dict) -> dict:
        """Insert a new user item."""
        self.table.put_item(Item=item)
        logger.info(f"Created user {item['userId']}")
        return item

    def update(self, user_id: str, updates: dict) -> dict:
        """Update attributes of an existing user."""
        update_expr = 'SET ' + ', '.join([f'#{k} = :{k}' for k in updates])
        result = self.table.update_item(
            Key={'userId': user_id},
            UpdateExpression=update_expr,
            ExpressionAttributeNames={f'#{k}': k for k in updates},
            ExpressionAttributeValues={f':{k}': v for k, v in updates.items()},
            ReturnValues='ALL_NEW'
        )
        logger.info(f"Updated user {user_id}")
        return result['Attributes']

    def delete(self, user_id: str) -> None:
        """Delete a user by userId."""
        self.table.delete_item(Key={'userId': user_id})
        logger.info(f"Deleted user {user_id}")
