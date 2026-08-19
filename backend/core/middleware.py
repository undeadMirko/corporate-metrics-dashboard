import uuid
import threading

# Thread-local storage for correlation ID
_local = threading.local()

def get_correlation_id():
    return getattr(_local, 'correlation_id', 'unknown')

class CorrelationIdMiddleware:
    """
    Middleware to extract or generate a Correlation ID for each request.
    Useful for tracing requests across microservices and structured logs.
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        correlation_id = request.headers.get('X-Correlation-Id', str(uuid.uuid4()))
        _local.correlation_id = correlation_id
        request.correlation_id = correlation_id

        response = self.get_response(request)

        # Attach Correlation ID to response
        response['X-Correlation-Id'] = correlation_id
        return response
