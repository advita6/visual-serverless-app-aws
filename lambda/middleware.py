"""
Optional AWS Lambda Powertools integration for structured logging,
tracing, and metrics. Install: pip install aws-lambda-powertools
"""
try:
    from aws_lambda_powertools import Logger, Tracer, Metrics
    from aws_lambda_powertools.metrics import MetricUnit
    from aws_lambda_powertools.utilities.typing import LambdaContext

    logger = Logger(service="visual-serverless-app")
    tracer = Tracer(service="visual-serverless-app")
    metrics = Metrics(namespace="VisualServerlessApp", service="users-api")

    def powertools_middleware(handler):
        """Decorator applying Powertools logger, tracer, and metrics."""
        @logger.inject_lambda_context(log_event=True)
        @tracer.capture_lambda_handler
        @metrics.log_metrics(capture_cold_start_metric=True)
        def wrapper(event, context: LambdaContext):
            metrics.add_metric(name="ApiInvocations", unit=MetricUnit.Count, value=1)
            return handler(event, context)
        return wrapper

    POWERTOOLS_AVAILABLE = True

except ImportError:
    # Powertools not installed — fall back to standard logging
    POWERTOOLS_AVAILABLE = False

    def powertools_middleware(handler):
        return handler
