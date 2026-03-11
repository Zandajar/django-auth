from rest_framework.views import APIView
from rest_framework.response import Response
from .services import AuthService
from .models import User
from .authentication import JWTAuthentication


class RegisterAPIView(APIView):
    def post(self, request):
        data = request.data
        if data["password"] != data["password_confirm"]:
            return Response({"error": "Passwords mismatch"}, status=400)

        User.objects.create_user(
            email=data["email"],
            password=data["password"],
            first_name=data["first_name"],
            last_name=data["last_name"],
            patronymic=data.get("patronymic", ""),
        )
        return Response({"message": "User created"}, status=201)


class LoginAPIView(APIView):
    def post(self, request):
        try:
            token = AuthService.authenticate(
                email=request.data.get("email"), password=request.data.get("password")
            )
            return Response({"token": token}, status=200)
        except ValueError as e:
            return Response({"error": str(e)}, status=401)


class ProfileAPIView(APIView):
    authentication_classes = [JWTAuthentication]

    def delete(self, request):
        AuthService.soft_delete(request.user, request.auth)
        return Response({"message": "Account deleted and logged out"}, status=204)
