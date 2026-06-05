from rest_framework_simplejwt.tokens import RefreshToken
from users.api.serializers import UserRegisterSerializer
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework import status
from rest_framework_simplejwt.exceptions import AuthenticationFailed
from rest_framework.authtoken.models import Token

@api_view(["POST",])
def registration_view(request):
    if request.method == "POST":
        serializer = UserRegisterSerializer(data=request.data)
        data = {}
        
        if serializer.is_valid():
            account = serializer.save()
            data["username"] = account.username
            data["email"] = account.email
            refresh = RefreshToken.for_user(account)
            data["refresh_token"] = str(refresh)
            data["access_token"] = str(refresh.access_token)
            data["response"] = "You have been successfully registered"
        else:
            data = serializer.errors
    
        return Response(data, status=status.HTTP_201_CREATED)

