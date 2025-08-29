from rest_framework import serializers

from core.user.serializers import UserSerializer
from core.user.models import User


class RegisterSerializer(UserSerializer):
    # Registration serializer for requests and user creation, min of 8character password and hidden password
    
    class Meta:
        model = User
        fields = [
            'id',
            # 'bio', 'avatar',
            'email', 'username', 'first_name', 'last_name',  'password'
        ]
        
        def create(self, validated_data):
            return User.objects.create_user(**validated_data)