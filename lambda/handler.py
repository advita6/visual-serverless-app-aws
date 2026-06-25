import json
import boto3
import os
import logging
import uuid
from datetime import datetime
from errors import UserNotFoundError, ValidationError, DatabaseError, validate_user_body, error_response

logger = logging.getLogger()
logger.setLevel(logging.INFO)

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table(os.environ['DYNAMODB_TABLE'])


def lambda_handler(event, context):
    """Main Lambda handler routing HTTP methods to CRUD operations."""
    logger.info(f"Received event: {json.dumps(event)}")
    
    http_method = event.get('httpMethod', '')
    path = event.get('path', '')
    path_parameters = event.get('pathParameters') or {}
    
    try:
        if http_method == 'GET' and path == '/users':
            return get_all_users(event)
        elif http_method == 'GET' and '/users/' in path:
            return get_user(path_parameters.get('userId'))
        elif http_method == 'POST' and path == '/users':
            body = json.loads(event.get('body') or '{}')
            return create_user(body)
        elif http_method == 'PUT' and '/users/' in path:
            body = json.loads(event.get('body') or '{}')
            return update_user(path_parameters.get('userId'), body)
        elif http_method == 'DELETE' and '/users/' in path:
            return delete_user(path_parameters.get('userId'))
        else:
            return error_response(404, 'Route not found')
    except ValidationError as e:
        logger.warning(f"Validation error: {e}")
        return error_response(400, str(e), e.field)
    except UserNotFoundError as e:
        logger.warning(f"Not found: {e}")
        return error_response(404, str(e))
    except DatabaseError as e:
        logger.error(f"Database error: {e}")
        return error_response(500, 'Database error')
    except Exception as e:
        logger.error(f"Unexpected error: {e}", exc_info=True)
        return error_response(500, 'Internal server error')


def get_all_users(event):
    query_params = event.get('queryStringParameters') or {}
    limit = int(query_params.get('limit', 100))
    result = table.scan(Limit=min(limit, 500))
    return success_response(200, {
        'items': result['Items'],
        'count': result.get('Count', 0)
    })


def get_user(user_id):
    if not user_id:
        raise ValidationError('userId path parameter is required')
    result = table.get_item(Key={'userId': user_id})
    item = result.get('Item')
    if not item:
        raise UserNotFoundError(user_id)
    return success_response(200, item)


def create_user(body):
    validate_user_body(body, required_fields=['name', 'email'])
    user_id = str(uuid.uuid4())
    item = {
        'userId': user_id,
        'createdAt': datetime.utcnow().isoformat(),
        'updatedAt': datetime.utcnow().isoformat(),
        **body
    }
    table.put_item(Item=item)
    return success_response(201, item)


def update_user(user_id, body):
    if not user_id:
        raise ValidationError('userId path parameter is required')
    validate_user_body(body)
    body['updatedAt'] = datetime.utcnow().isoformat()
    update_expr = 'SET ' + ', '.join([f'#{k} = :{k}' for k in body])
    expr_names = {f'#{k}': k for k in body}
    expr_values = {f':{k}': v for k, v in body.items()}
    result = table.update_item(
        Key={'userId': user_id},
        UpdateExpression=update_expr,
        ExpressionAttributeNames=expr_names,
        ExpressionAttributeValues=expr_values,
        ReturnValues='ALL_NEW'
    )
    return success_response(200, result['Attributes'])


def delete_user(user_id):
    if not user_id:
        raise ValidationError('userId path parameter is required')
    table.delete_item(Key={'userId': user_id})
    return success_response(200, {'message': f'User {user_id} deleted'})


def success_response(status_code, body):
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': 'Content-Type,X-Amz-Date,Authorization',
            'Access-Control-Allow-Methods': 'GET,POST,PUT,DELETE,OPTIONS'
        },
        'body': json.dumps(body, default=str)
    }
