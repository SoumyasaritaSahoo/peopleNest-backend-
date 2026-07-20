from rest_framework.views import APIView
from rest_framework import status

from apps.accounts.serializers import LoginSerializer
from apps.accounts.services import AuthenticationService
from apps.common.api_response import ApiResponse

from rest_framework.permissions import IsAuthenticated
from apps.accounts.serializers import MeSerializer

class LoginAPIView(APIView):

    authentication_classes = []
    permission_classes = []

    def post(self, request):

        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            return ApiResponse.error(
                message="Validation Error",
                errors=serializer.errors,
                status_code=status.HTTP_400_BAD_REQUEST
            )

        result = AuthenticationService.login(
            email=serializer.validated_data["email"],
            password=serializer.validated_data["password"],
        )

        return ApiResponse.success(
            message="Login Successful",
            data={
                "user": {
                    "id": str(result["user"].id),
                    "email": result["user"].email,
                    "first_name": result["user"].first_name,
                    "last_name": result["user"].last_name,
                    "is_verified": result["user"].is_verified,
                },
                "access_token": result["access"],
                "refresh_token": result["refresh"],
            }
        )

        
class MeAPIView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        user = AuthenticationService.get_current_user(request.user)

        serializer = MeSerializer(user)

        return ApiResponse.success(
            message="User fetched successfully",
            data=serializer.data
        )