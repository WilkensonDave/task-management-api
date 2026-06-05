from users.models import User
from rest_framework import serializers

class UserRegisterSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(style={"input_type": "password"}, write_only=True)
    
    class Meta:
        model = User
        fields = ["email", "username", "password", "password2", "profile_image"]
        extra_kwargs = {
            "password": {"write_only":True}
        }
    
    def save(self):
        password = self.validated_data["password"]
        password2 = self.validated_data["password2"]
        
        if password != password2:
            raise serializers.ValidationError({"error":"Password and Password2 should be the same."})
        
        if User.objects.filter(email=self.validated_data["email"]).exists():
            raise serializers.ValidationError({"error":"This email already exists."})
        
        account = User(email=self.validated_data["email"], username=self.validated_data["username"])
        account.set_password(password)
        account.save()
        return account
        