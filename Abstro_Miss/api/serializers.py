from rest_framework import serializers
from Abstro_Miss.models import User , Role , UserProfile
from django.core.validators import validate_email
import re
import bcrypt
from django.core.exceptions import ValidationError as DjangoValidationerror


class User_Seria(serializers.ModelSerializer):
    email = serializers.EmailField(required=True)
    username = serializers.CharField(required=True)
    password = serializers.CharField(write_only=True,required=True)
    confirm_password = serializers.CharField(write_only=True,required=True)
    number = serializers.CharField(required=True)
    location = serializers.CharField(required=True)
    class Meta:
        model = User
        fields = ['id','email','username','password','confirm_password', 'number','location']

    def validate(self,data):
        if 'password' in data and 'confirm_password' in data:
            if data['password'] != data['confirm_password']:
                raise serializers.ValidationError('the password didnt match')
        return super().validate(data)

    def validate_email(self,value):
            if(User.objects.filter(email=value).exists()):
                raise serializers.ValidationError('this email is invalid')
            try:
                validate_email(value)
            except DjangoValidationError:
                raise serializers.ValidationError('the email was entered in a wrong formate')
            return value
        
    def validate_password(self,value): 
            
            if len(value)<8:
                print("now its ok")
                raise serializers.ValidationError('the password must not to be less than 8 chars')
            if not re.search(r"[A-Z]",value):
                raise serializers.ValidationError('password must contain one capital letter at least')
            if not re.search(r"[0-9]",value):
                raise serializers.ValidationError('password must contain one number at least')
            return value
        
    def validate_username(self,value):
        if(User.objects.filter(username=value).exists()):
            raise serializers.ValidationError('this username is invalid')
        return value
    

    def create(self,validated_data):
            validated_data.pop('confirm_password')
            user = User(**validated_data)

            password = validated_data['password']
            p_bytes = password.encode('utf-8')
            hashed = bcrypt.hashpw(p_bytes,bcrypt.gensalt())
            h_str = hashed.decode('utf-8')

            user.password = h_str
            user.save()
            return user


class Role_Seria(serializers.ModelSerializer):
    class Meta:
        model = Role
        fields = ['role_name']


class UserProfile_Seria(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = ['user','roles']