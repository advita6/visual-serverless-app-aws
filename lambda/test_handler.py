import json
import pytest
from unittest.mock import MagicMock, patch
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# Mock environment variables before import
os.environ['DYNAMODB_TABLE'] = 'test-table'

with patch('boto3.resource') as mock_resource:
    mock_table = MagicMock()
    mock_resource.return_value.Table.return_value = mock_table
    import handler


def make_event(method, path, path_params=None, body=None):
    return {
        'httpMethod': method,
        'path': path,
        'pathParameters': path_params,
        'body': json.dumps(body) if body else None
    }


def test_get_all_users():
    handler.table.scan.return_value = {'Items': [{'userId': '123', 'name': 'Alice'}]}
    event = make_event('GET', '/users')
    result = handler.lambda_handler(event, {})
    assert result['statusCode'] == 200
    body = json.loads(result['body'])
    assert len(body) == 1


def test_get_user_not_found():
    handler.table.get_item.return_value = {}
    event = make_event('GET', '/users/999', path_params={'userId': '999'})
    result = handler.lambda_handler(event, {})
    assert result['statusCode'] == 404


def test_create_user():
    handler.table.put_item.return_value = {}
    event = make_event('POST', '/users', body={'name': 'Bob', 'email': 'bob@example.com'})
    result = handler.lambda_handler(event, {})
    assert result['statusCode'] == 201
    body = json.loads(result['body'])
    assert 'userId' in body
    assert body['name'] == 'Bob'


def test_delete_user():
    handler.table.delete_item.return_value = {}
    event = make_event('DELETE', '/users/123', path_params={'userId': '123'})
    result = handler.lambda_handler(event, {})
    assert result['statusCode'] == 200


def test_unknown_route():
    event = make_event('PATCH', '/unknown')
    result = handler.lambda_handler(event, {})
    assert result['statusCode'] == 404


def test_cors_headers():
    handler.table.scan.return_value = {'Items': []}
    event = make_event('GET', '/users')
    result = handler.lambda_handler(event, {})
    assert result['headers']['Access-Control-Allow-Origin'] == '*'
