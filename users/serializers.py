from rest_framework import serializers
from .models import User


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 
                 'phone_number', 'date_of_birth', 'membership_start_date', 
                 'membership_end_date', 'is_active_member', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']
