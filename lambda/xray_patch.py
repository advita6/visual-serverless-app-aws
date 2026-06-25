"""
Patch boto3 clients with X-Ray SDK for end-to-end tracing.
Import this module at the top of handler.py when X-Ray is enabled.
"""
import os

XRAY_ENABLED = os.environ.get('AWS_XRAY_DAEMON_ADDRESS') is not None

if XRAY_ENABLED:
    try:
        from aws_xray_sdk.core import patch_all
        patch_all()
    except ImportError:
        pass  # X-Ray SDK not installed; tracing disabled gracefully
