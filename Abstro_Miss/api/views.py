from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.permissions import AllowAny,IsAuthenticated
from rest_framework import viewsets , status
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth import authenticate
from .serializers import User_Seria , Role_Seria , UserProfile_Seria
from Abstro_Miss.models import User , Role , UserProfile
from .permissions import IsAdmin
import bcrypt

@api_view(['POST'])
def registration(request):
    if request.method=='POST':
        serializer = User_Seria(data=request.data)
        if serializer.is_valid():
            user = serializer.save()
            user_prof = UserProfile(user=user)
            user_prof.save()
            role = Role.objects.get(role_name="User")
            user_prof.roles.add(role)
            return Response({'message':'registration completed'},status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def login(request):
    if request.method=='POST':
        data = request.data
        email = data['email']
        password = data['password']
        p_bytes = password.encode('utf-8')
        try:
            user = User.objects.get(email=email)
            hashed = user.password.encode('utf-8')
            if bcrypt.checkpw(p_bytes,hashed):
                refresh = RefreshToken.for_user(user)
                serialized = User_Seria(user)
                return Response({"user": serialized.data,
                             "refresh": str(refresh),
                             "access": str(refresh.access_token)},status=status.HTTP_200_OK)
            else:
                return Response({"message": "invalid password"},status=status.HTTP_401_UNAUTHORIZED)
        except:
            return Response({"message": "email was not recognized"},status=status.HTTP_401_UNAUTHORIZED)


@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    if request.method=='DELETE':
        data = request.data
        id = data['id']
        password = data['password']
        p_bytes = password.encode('utf-8')
        try:
            user = User.objects.get(id=id)
            hashed = user.password.encode('utf-8')
            if bcrypt.checkpw(p_bytes,hashed):
                user.delete()
                return Response({"message": "this account deleted successfully"},status=status.HTTP_200_OK)
            else:
                return Response({"message": "invalid password"},status=status.HTTP_401_UNAUTHORIZED)
        except:
            return Response({"message": "id was not recognized"},status=status.HTTP_400_BAD_REQUEST)


@api_view(['PATCH'])
@permission_classes([IsAuthenticated])
def update_account(request):
    if request.method=='PATCH':
        data = request.data
        id = data['id']
        password = data['password']
        p_bytes = password.encode('utf-8')
        try:
            user = User.objects.get(id=id)
            hashed = user.password.encode('utf-8')
            if bcrypt.checkpw(p_bytes,hashed):
                if "password" in data["updated_data"]:
                    return Response({"message": "change password not allowed here"},status=status.HTTP_400_BAD_REQUEST)
                serializer = User_Seria(user,data=data["updated_data"],partial=True)
                if serializer.is_valid():
                    serializer.save()
                    return Response({"message": "Update is completed successfully"},status=status.HTTP_200_OK)
                return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
            else:
                return Response({"message": "invalid password"},status=status.HTTP_401_UNAUTHORIZED)
        except:
            return Response({"message": "not found"},status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def change_password(request):
    if request.method=='POST':
        data = request.data
        id = data['id']
        password = data['password']
        p_bytes = password.encode('utf-8')
        try:
            user = User.objects.get(id=id)
            hashed = user.password.encode('utf-8')
            if bcrypt.checkpw(p_bytes,hashed):
                serializer = User_Seria(user,data=data["new_password"])
                if serializer.validate_password(data["new_password"]["password"]):
                    if data["new_password"]["password"]==data["new_password"]["confirm_password"]:
                        password = data["new_password"]["password"]
                        p_bytes = password.encode('utf-8')
                        hashed = bcrypt.hashpw(p_bytes,bcrypt.gensalt())
                        h_str = hashed.decode('utf-8')
                        user.password = h_str
                        user.save()
                        return Response({"message": "change password completed successfully"},status=status.HTTP_200_OK)
                    return Response({"message": "the password didnt match"},status=status.HTTP_400_BAD_REQUEST)
                return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
            else:
                return Response({"message": "invalid password"},status=status.HTTP_401_UNAUTHORIZED)
        except:
            return Response({"message": "not found"},status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def users_list(request):
    if request.method=='GET':
        users = User.objects.all()
        serializer = User_Seria(users,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def roles_list(request):
    if request.method=='GET':
        rols = Role.objects.all()
        serializer = Role_Seria(rols,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)


@api_view(['POST'])
@permission_classes([IsAdmin])
def promote_to_admin(request):
    if request.method=='POST':
        data = request.data
        user = User.objects.get(id = data["id"])
        user_prof = UserProfile.objects.get(user=user)
        user_prof.roles.add(Role.objects.get(role_name='Admin'))
        return Response({"message":"promoted to Admin Successfully"},status=status.HTTP_200_OK)


