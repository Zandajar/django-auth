from .models import RolePermission


class PermissionService:
    @staticmethod
    def check_user_access(user, resource_name, action_name):
        return RolePermission.objects.filter(
            role__userrole__user=user,
            resource__name=resource_name,
            action__name=action_name,
        ).exists()
