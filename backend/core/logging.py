import logging
from .middleware import get_correlation_id

class CorrelationIdFilter(logging.Filter):
    """
    Injects correlation_id into the log records.
    """
    def filter(self, record):
        record.correlation_id = get_correlation_id()
        return True
