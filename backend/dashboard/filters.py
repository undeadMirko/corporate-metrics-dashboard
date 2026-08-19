import django_filters
from .models import Metric

class MetricFilter(django_filters.FilterSet):
    """
    Advanced filtering for the Metric model.
    """
    value_gte = django_filters.NumberFilter(field_name="value", lookup_expr='gte')
    value_lte = django_filters.NumberFilter(field_name="value", lookup_expr='lte')
    created_after = django_filters.DateTimeFilter(field_name="created_at", lookup_expr='gte')

    class Meta:
        model = Metric
        fields = ['category', 'region', 'value_gte', 'value_lte', 'created_after']
