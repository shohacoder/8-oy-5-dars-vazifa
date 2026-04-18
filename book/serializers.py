from rest_framework import serializers
from django.contrib.auth import get_user_model

from .models import Category, Book

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password1 = serializers.CharField(min_length=8, max_length = 111, write_only=True)
    password2 = serializers.CharField(min_length=8, max_length = 111, write_only=True)
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    def validate_username(self, value):
        if User.objects.filter(username=value).exists():
            raise serializers.ValidationError('bu username bor')
        
        return value
    
    def validate_email(self, value):
        if '@' not in value and '.' not in value:
            raise serializers.ValidationError("emailda '@' va '.' bolishi shart ")
        return value
    
    def validate(self, attrs):
        password1 = attrs.get('password1')
        password2 = attrs.get('password2')

        if password1 != password2:
            raise serializers.ValidationError({
                'password' : 'Passwords not match'
            })
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('password2')
        password = validated_data.pop('password1')
        return User.objects.create_user(**validated_data, password=password)


class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ['id']
        
    def validate_name(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Category nomi 3 ta belgidan koproq bolishi kerak")
        return value
    
class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'

    def validate_title(self, value):
        if len(value) < 3:
            raise serializers.ValidationError("Nomi juda qisqa")
        return value
    
    def validate_name(self, value):
        
        if not value.istitle():
            raise serializers.ValidationError('Nomi katta harfda bolishi kerak')
        
        return value
    
    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError("Narx 0 dan katta bolishi kerak")
        return value


