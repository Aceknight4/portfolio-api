from rest_framework.permissions import BasePermission, SAFE_METHODS


class IsAdminOrReadOnly(BasePermission):
    """
    Public: GET, HEAD, OPTIONS only.
    Admin (is_staff): full read and write access.
    """
    def has_permission(self, request, view):
        if request.method in SAFE_METHODS:
            return True
        return bool(request.user and request.user.is_staff)


class IsAdminOnly(BasePermission):
    """
    Used for contact messages and admin CMS endpoints.
    Only is_staff users can access at all.
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_staff)