from rest_framework import permissions

class IsProfessorUser(permissions.BasePermission):
    """
    Allow access only to users with role 'professor'.
    """

    def has_permission(self, request, view):
      return bool(request.user and request.user.is_authenticated and request.user.role == 'professor')  