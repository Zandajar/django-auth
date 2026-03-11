from rest_framework.views import APIView
from rest_framework.response import Response
from apps.identity.authentication import JWTAuthentication
from .permissions import RBACPermission
from .models import Role, Resource, Action, RolePermission


class AdminRoleAPIView(APIView):
    authentication_classes = [JWTAuthentication]
    permission_classes = [RBACPermission]

    resource = "rbac_rules"

    def get(self, request):
        roles = Role.objects.prefetch_related(
            "rolepermission_set__resource", "rolepermission_set__action"
        ).all()

        data = []
        for role in roles:
            permissions_list = []
            for perm in role.rolepermission_set.all():
                permissions_list.append(
                    {"resource": perm.resource.name, "action": perm.action.name}
                )
            data.append(
                {
                    "role_id": role.id,
                    "role_name": role.name,
                    "permissions": permissions_list,
                }
            )

        return Response({"success": True, "results": data})

    def post(self, request):
        role_id = request.data.get("role_id")
        resource_name = request.data.get("resource_name")
        action_name = request.data.get("action_name")

        try:
            role = Role.objects.get(id=role_id)
            resource = Resource.objects.get(name=resource_name)
            action = Action.objects.get(name=action_name)

            RolePermission.objects.get_or_create(
                role=role, resource=resource, action=action
            )
            return Response(
                {"success": True, "message": "Permission granted"}, status=201
            )

        except (Role.DoesNotExist, Resource.DoesNotExist, Action.DoesNotExist):
            raise ValueError("Role, Resource, or Action not found")

    def delete(self, request):
        role_id = request.data.get("role_id")
        resource_name = request.data.get("resource_name")
        action_name = request.data.get("action_name")

        deleted, _ = RolePermission.objects.filter(
            role_id=role_id, resource__name=resource_name, action__name=action_name
        ).delete()

        if deleted:
            return Response(
                {"success": True, "message": "Permission revoked"}, status=200
            )
        raise ValueError("Permission not found")
