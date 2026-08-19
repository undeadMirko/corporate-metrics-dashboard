from rest_framework import permissions

class IsAdminOrManagerOrReadOnly(permissions.BasePermission):
    """
    Custom permission for RBAC:
    - Admins and Managers can create/update metrics.
    - Standard Users can only view them.
    """
    def has_permission(self, request, view):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_authenticated and (request.user.is_admin() or request.user.is_manager())

class IsOwnerOrAdmin(permissions.BasePermission):
    """
    Object-level permission:
    - Only the owner or an admin can modify or delete a specific metric.
    """
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        return request.user.is_admin() or obj.owner == request.user
