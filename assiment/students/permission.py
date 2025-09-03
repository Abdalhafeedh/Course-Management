from rest_framework import permissions

class IsStudentUser(permissions.BasePermission):
    """
    Allow access only to users with role 'student'.
    """

    def has_permission(self, request, view):
      return bool(request.user and request.user.is_authenticated and request.user.role == 'student')  