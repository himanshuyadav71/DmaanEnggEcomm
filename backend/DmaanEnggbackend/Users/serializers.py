from rest_framework import serializers
from .models import Users
import re


class UserSerializer(serializers.ModelSerializer):

    class Meta:
        model = Users
        fields = ['name', 'email', 'phone', 'gender', 'password', 'role']

    def validate_name(self, value):
        if not value.replace(" ", "").isalpha():
            raise serializers.ValidationError("Name should only contain letters and spaces.")
        if not (2 <= len(value) <= 50):
            raise serializers.ValidationError("Name must be between 2 and 100 characters long.")
        return value

    def validate_email(self, value):
        if not (5 <= len(value) <= 100):
            raise serializers.ValidationError("Email must be between 5 and 50 characters long.")
        email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w{2,}$'
        if not re.match(email_pattern, value):
            raise serializers.ValidationError("Enter a valid email address.")
        return value

    def validate_phone(self, value):
        if not re.match(r'^[0-9]{10,15}$', value):
            raise serializers.ValidationError("Phone number must be 10 to 15 digits.")
        return value

    def validate_password(self, value):
        if not (8 <= len(value) <= 70):
            raise serializers.ValidationError("Password must be between 8 and 70 characters.")
        if not re.search(r'[A-Z]', value):
            raise serializers.ValidationError("Password must contain at least one uppercase letter.")
        if not re.search(r'[0-9]', value):
            raise serializers.ValidationError("Password must contain at least one digit.")
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', value):
            raise serializers.ValidationError("Password must contain at least one special character.")
        return value

    def validate_role(self, value):
        if not value.isalpha():
            raise serializers.ValidationError("Role should only contain letters.")
        return value