from django.contrib.auth import authenticate
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.exceptions import AuthenticationFailed


class AuthenticationService:

    @staticmethod
    def login(email, password):
        """
        Authenticate user and generate JWT tokens.
        """

        user = authenticate(
            email=email,
            password=password
        )

        if not user:
            raise AuthenticationFailed("Invalid email or password.")

        if not user.is_active:
            raise AuthenticationFailed("Your account is inactive.")

        refresh = RefreshToken.for_user(user)

        return {
            "user": user,
            "access": str(refresh.access_token),
            "refresh": str(refresh),
        }




    @staticmethod
    def get_current_user(user):
        return user