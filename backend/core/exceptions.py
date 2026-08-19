from rest_framework.views import exception_handler
from rest_framework.response import Response
from django.http import Http404
from django.core.exceptions import PermissionDenied
import logging

logger = logging.getLogger(__name__)

def rfc7807_exception_handler(exc, context):
    """
    Custom Exception Handler to format responses according to RFC 7807.
    """
    response = exception_handler(exc, context)

    if response is not None:
        status_code = response.status_code
        request = context.get('request')
        instance = request.build_absolute_uri() if request else None

        problem_details = {
            "type": "about:blank",
            "title": str(exc.__class__.__name__),
            "status": status_code,
            "detail": str(exc),
            "instance": instance,
        }

        # If it's a validation error, include field-specific details
        if isinstance(response.data, dict) and 'detail' not in response.data:
            problem_details['invalid_params'] = response.data
            problem_details['detail'] = "Validation failed for one or more fields."
            problem_details['title'] = "Validation Error"

        elif isinstance(response.data, list):
            problem_details['detail'] = response.data[0]
            
        elif 'detail' in response.data:
            problem_details['detail'] = response.data['detail']

        # Log the exception for traceability
        logger.error(f"Exception handled: {exc}", exc_info=True)

        return Response(problem_details, status=status_code)

    return None
