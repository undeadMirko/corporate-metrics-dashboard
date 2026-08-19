from rest_framework import viewsets
from .models import Metric
from .serializers import MetricSerializer
from .filters import MetricFilter
from .permissions import IsAdminOrManagerOrReadOnly, IsOwnerOrAdmin
from rest_framework.permissions import IsAuthenticated

class MetricViewSet(viewsets.ModelViewSet):
    """
    ViewSet for managing metrics.
    Supports advanced filtering and RBAC permissions.
    """
    queryset = Metric.objects.all().order_by('-created_at')
    serializer_class = MetricSerializer
    filterset_class = MetricFilter
    permission_classes = [IsAuthenticated, IsAdminOrManagerOrReadOnly, IsOwnerOrAdmin]

    def perform_create(self, serializer):
        """
        Assign the owner of the metric to the user creating it.
        """
        serializer.save(owner=self.request.user)
