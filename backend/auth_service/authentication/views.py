
import os
import jwt

from datetime import datetime, timedelta, timezone

from django.contrib.auth.hashers import check_password
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import User
from .serializers import LoginSerializer


class LoginView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )

        email = serializer.validated_data["email"]
        password = serializer.validated_data["password"]

        user = User.objects.filter(email=email).first()

        if user is None or not user.is_active:
            return Response(
                {"error": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        if not check_password(password, user.password_hash):
            return Response(
                {"error": "Invalid email or password"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        now = datetime.now(timezone.utc)

        payload = {
            "sub": str(user.user_id),
            "email": user.email,
            "role": user.role,
            "creche_id": user.creche_id,
            "iat": now,
            "exp": now + timedelta(minutes=15),
            "type": "access"
        }

        token = jwt.encode(
            payload,
            os.environ["JWT_SECRET"],
            algorithm="HS256"
        )

        return Response({
            "message": "Login successful",
            "access_token": token,
            "token_type": "Bearer",
            "expires_in": 900,
            "user": {
                "user_id": user.user_id,
                "first_name": user.first_name,
                "last_name": user.last_name,
                "email": user.email,
                "role": user.role,
                "creche_id": user.creche_id
            }
        }, status=status.HTTP_200_OK)
