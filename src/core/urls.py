from django.urls import path
from apps.identity.views import RegisterAPIView, LoginAPIView, ProfileAPIView
from apps.access_control.views import AdminRoleAPIView
from apps.business.views import DocumentsAPIView, ApproveDocumentAPIView

urlpatterns = [
    # Аутентификация
    path("api/auth/register/", RegisterAPIView.as_view()),
    path("api/auth/login/", LoginAPIView.as_view()),
    path("api/auth/profile/", ProfileAPIView.as_view()),
    # Админ
    path("api/admin/roles/", AdminRoleAPIView.as_view()),
    # Бизнес-приложение
    path("api/documents/", DocumentsAPIView.as_view()),
    path("api/documents/<int:doc_id>/approve/", ApproveDocumentAPIView.as_view()),
]
