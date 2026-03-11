from django.core.management.base import BaseCommand
from apps.identity.models import User
from apps.access_control.models import Role, Resource, Action, RolePermission, UserRole


class Command(BaseCommand):
    help = "Наполнение БД тестовыми данными"

    def handle(self, *args, **kwargs):
        # 1. Очистка
        User.objects.all().delete()
        Role.objects.all().delete()
        Resource.objects.all().delete()
        Action.objects.all().delete()

        # 2. Создание объектов
        a_read = Action.objects.create(name="READ")
        a_create = Action.objects.create(name="CREATE")
        res_docs = Resource.objects.create(name="documents")
        res_rbac = Resource.objects.create(name="rbac_rules")
        role_admin = Role.objects.create(name="Admin")
        role_manager = Role.objects.create(name="Manager")

        # 3. Назначение прав
        RolePermission.objects.create(role=role_admin, resource=res_rbac, action=a_read)
        RolePermission.objects.create(
            role=role_admin, resource=res_rbac, action=a_create
        )
        RolePermission.objects.create(
            role=role_manager, resource=res_docs, action=a_read
        )

        # 4. Пользователи
        admin = User.objects.create_user(
            email="admin@test.com",
            password="123",
            first_name="Иван",
            last_name="Админов",
        )
        manager = User.objects.create_user(
            email="manager@test.com",
            password="123",
            first_name="Петр",
            last_name="Менеджеров",
        )

        # 5. Роли
        UserRole.objects.create(user=admin, role=role_admin)
        UserRole.objects.create(user=manager, role=role_manager)

        self.stdout.write(self.style.SUCCESS("БД успешно заполнена тестовыми данными"))
