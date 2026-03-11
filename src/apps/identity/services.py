import jwt
import datetime
from django.conf import settings
from .models import User, BlacklistedToken


class AuthService:
    @staticmethod
    def generate_token(user):
        payload = {
            "user_id": user.id,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(days=1),
            "iat": datetime.datetime.utcnow(),
        }
        return jwt.encode(payload, settings.SECRET_KEY, algorithm="HS256")

    @staticmethod
    def authenticate(email, password):
        user = User.objects.filter(email=email).first()
        if not user or not user.check_password(password) or not user.is_active:
            raise ValueError("Invalid credentials or user is deactivated")
        return AuthService.generate_token(user)

    @staticmethod
    def logout(token):
        BlacklistedToken.objects.create(token=token)

    @staticmethod
    def soft_delete(user, token):
        user.is_active = False
        user.save()
        AuthService.logout(token)
