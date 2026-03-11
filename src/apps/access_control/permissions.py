from rest_framework.permissions import BasePermission
from .services import PermissionService


class RBACPermission(BasePermission):
    DEFAULT_ACTION_MAP = {
        "GET": "READ",
        "POST": "CREATE",
        "PUT": "UPDATE",
        "PATCH": "UPDATE",
        "DELETE": "DELETE",
    }

    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False

        resource_name = getattr(view, "resource", None)
        if not resource_name:
            return True

        action_map = getattr(view, "action_map", self.DEFAULT_ACTION_MAP)
        required_action = action_map.get(request.method)

        if not required_action:
            return False

        return PermissionService.check_user_access(
            user=request.user, resource_name=resource_name, action_name=required_action
        )
