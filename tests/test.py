import requests
import time

BASE_URL = "http://127.0.0.1:8000/api"


def print_step(step_num, description, response, expected_status=None):
    status = response.status_code
    is_success = (
        status == expected_status if expected_status else status in [200, 201, 204]
    )
    icon = "Успешно" if is_success else "Ошибка"
    print(f"\n[Шаг {step_num}] {description}")
    print(f"   HTTP Статус: {status} | Результат: {icon}")
    if status != 204:
        try:
            print(f"   Ответ: {response.json()}")
        except:
            print(f"   Ответ: {response.text}")
    time.sleep(0.5)


# 1. Логин Менеджера
res = requests.post(
    f"{BASE_URL}/auth/login/", json={"email": "manager@test.com", "password": "123"}
)
# Достаем токен из JSON
manager_token = res.json().get("token")
headers_manager = {"Authorization": f"Bearer {manager_token}"}

print_step(1, "Вход в систему (Менеджер)", res, 200)

# 2. Менеджер читает документы
res = requests.get(f"{BASE_URL}/documents/", headers=headers_manager)
print_step(2, "Менеджер читает документы (GET /documents/)", res, 200)

# 3. Менеджер пытается создать документ(Запрет)
res = requests.post(
    f"{BASE_URL}/documents/", headers=headers_manager, json={"title": "Test"}
)
print_step(3, "Менеджер пытается создать документ (ожидаем 403)", res, 403)

# 4. Логин Админа
res = requests.post(
    f"{BASE_URL}/auth/login/", json={"email": "admin@test.com", "password": "123"}
)
admin_token = res.json().get("token")
headers_admin = {"Authorization": f"Bearer {admin_token}"}
print_step(4, "Вход в систему (Админ)", res, 200)

# 5. Админ выдает Менеджеру право CREATE
roles_res = requests.get(f"{BASE_URL}/admin/roles/", headers=headers_admin).json()
manager_role_id = next(
    r["role_id"] for r in roles_res["results"] if r["role_name"] == "Manager"
)
res = requests.post(
    f"{BASE_URL}/admin/roles/",
    headers=headers_admin,
    json={
        "role_id": manager_role_id,
        "resource_name": "documents",
        "action_name": "CREATE",
    },
)
print_step(5, "Админ выдает Менеджеру право CREATE", res, 201)

# 6. Менеджер снова пытается создать документ (УСПЕХ)
res = requests.post(
    f"{BASE_URL}/documents/", headers=headers_manager, json={"title": "Test"}
)
print_step(6, "Менеджер создает документ (теперь разрешено)", res, 201)

# 7. Мягкое удаление пользователя
res = requests.delete(f"{BASE_URL}/auth/profile/", headers=headers_manager)
print_step(7, "Мягкое удаление Менеджера", res, 204)

# 8. Проверка, что токен больше не работает
res = requests.get(f"{BASE_URL}/documents/", headers=headers_manager)
print_step(8, "Попытка доступа с удаленного аккаунта (ожидаем 403)", res, 403)

# 9. Попытка входа с несуществующим email
res = requests.post(
    f"{BASE_URL}/auth/login/",
    json={"email": "ghost@test.com", "password": "anypassword"},
)
print_step(9, "Вход с несуществующего аккаунта (ожидаем 401)", res, 401)

# 10. Попытка входа с неверным паролем для существующего пользователя
res = requests.post(
    f"{BASE_URL}/auth/login/",
    json={"email": "admin@test.com", "password": "wrongpassword"},
)
print_step(10, "Вход с неверным паролем (ожидаем 401)", res, 401)
