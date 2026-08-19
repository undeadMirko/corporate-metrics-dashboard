from django.db import models
from core.models import User

class Metric(models.fields.Model):
    """
    Model representing a business metric for the dashboard.
    """
    name = models.CharField(max_length=255)
    value = models.DecimalField(max_digits=15, decimal_places=2)
    category = models.CharField(max_length=100)
    region = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='metrics', null=True, blank=True)

    def __str__(self):
        return f"{self.name} - {self.value}"
