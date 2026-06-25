"""Custom exception classes and error handling utilities for the Lambda handler."""


class UserNotFoundError(Exception):
    """Raised when a user is not found in DynamoDB."""
    def __init__(self, user_id: str):
        self.user_id = user_id
        super().__init__(f"User '{user_id}' not found")


class ValidationError(Exception):
    """Raised when request body validation fails."""
    def __init__(self, message: str, field: str = None):
        self.field = field
        super().__init__(message)


class DatabaseError(Exception):
    """Raised when a DynamoDB operation fails unexpectedly."""
    pass


def validate_user_body(body: dict, required_fields: list = None) -> None:
    """Validate user request body fields."""
    if not body:
        raise ValidationError("Request body is required")
    if required_fields:
        for field in required_fields:
            if field not in body:
                raise ValidationError(f"Missing required field: '{field}'", field=field)
    # Validate email format if provided
    if 'email' in body and '@' not in body['email']:
        raise ValidationError("Invalid email address format", field='email')
    # Validate name length if provided
    if 'name' in body and len(body['name']) > 255:
        raise ValidationError("Name must be 255 characters or fewer", field='name')


def error_response(status_code: int, message: str, field: str = None) -> dict:
    """Build a standardised error response dict."""
    body = {'message': message}
    if field:
        body['field'] = field
    return {
        'statusCode': status_code,
        'headers': {
            'Content-Type': 'application/json',
            'Access-Control-Allow-Origin': '*'
        },
        'body': __import__('json').dumps(body)
    }
