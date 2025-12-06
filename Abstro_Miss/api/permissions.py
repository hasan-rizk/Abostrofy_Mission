from rest_framework.permissions import BasePermission,IsAuthenticated
from rest_framework.decorators import api_view, permission_classes
class IsAdmin(BaseException):
    @permission_classes([IsAuthenticated])
    def has_permission(self,request,view):
        return request.user.userprofile.roles.filter(role_name='Admin').exists()