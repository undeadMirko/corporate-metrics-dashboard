from rest_framework import serializers
from .models import Metric

class MetricSerializer(serializers.ModelSerializer):
    """
    Serializer for the Metric model.
    """
    class Meta:
        model = Metric
        fields = '__all__'
        read_only_fields = ['owner', 'created_at', 'updated_at']
