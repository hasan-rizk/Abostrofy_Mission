# Abostrofy_Mission
## introduction:
This project provides a simulation of the actual authentication process, with all its distinctive features, for users across various software applications. It includes a database containing multiple user tables and other supporting tables to achieve features such as role classification. It also contains all the default user registration fields, allowing this project to be integrated into any software application.

## Features offered by this application:
A range of services such as: 
- Storing and saving user data in a secure SQLite3 database with validation of certain fields to ensure the accuracy of data passed to the API. 
- Login process and authentication token generation. 
- Secure account data deletion and modification. - Displaying basic user data and roles.

## EndPoints Documintations:
1- Registration (POST method)
```python
urlpatterns = [
    #POST
    url('register',views.registration,name='registration'),
```
This process registers user data, provided a set of conditions are met:
- All fields are required, and the password is entered correctly twice. 
```python
def validate(self,data):
        if 'password' in data and 'confirm_password' in data:
            if data['password'] != data['confirm_password']:
                raise serializers.ValidationError('the password didnt match')
        return super().validate(data)
```
- The email address format is valid and unique.
```python
def validate_email(self,value):
            if(User.objects.filter(email=value).exists()):
                raise serializers.ValidationError('this email is invalid')
            try:
                validate_email(value)
            except DjangoValidationError:
                raise serializers.ValidationError('the email was entered in a wrong formate')
            return value
```
- The password adheres to common security rules (at least 8 characters long and must contain at least one uppercase letter and one number).
```python
def validate_password(self,value): 
            
            if len(value)<8:
                print("now its ok")
                raise serializers.ValidationError('the password must not to be less than 8 chars')
            if not re.search(r"[A-Z]",value):
                raise serializers.ValidationError('password must contain one capital letter at least')
            if not re.search(r"[0-9]",value):
                raise serializers.ValidationError('password must contain one number at least')
            return value
```

 The user is then saved with password encrypting using bcrypt in python and after their role as a user is registered.

```python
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
```

 **example:**
 ```json
{
    "email":"ahmad@gmail.com",
    "username":"ahmad",
    "password":"Ahamd12345678",
    "confirm_password":"Ahamd12345678",
    "number":"0937082341",
    "location":"33.543212,33.765678"
}
 ```


 2- Login (POST method):
 ```python
 #POST
  url('login',views.login,name='login'),
 ```
in login process, an email address and password are sent, and verification is performed to confirm if the data is stored in the user table. An authentication token is then generated and sent with the response. 
```python
    ...
    ...
    refresh = RefreshToken.for_user(user)
    serialized = User_Seria(user)
    return Response({"user":  serialized.data,
                             "refresh": str(refresh),
                             "access": str(refresh.access_token)},status=status.HTTP_200_OK)
                             ...
                             ...
```
Note that the token is valid for 7 days.
```python
AUTH_USER_MODEL = 'Abstro_Miss.User'

SIMPLE_JWT= {
    'ACCESS_TOKEN_LIFETIME': timedelta(days=7)
}
```


3- Update Account(PATCH method):
```python
#PATCH
url('update_account',views.update_account,name='update_account'),
```
in user update process, the user account data is modified without requiring all of it to be entered; only the fields to be modified are needed. The password for the account to be modified must be entered.
but not to be updated here.
```python
...
...
if "password" in data["updated_data"]:
        return Response({"message": "change password not allowed here"},status=status.HTTP_400_BAD_REQUEST)
        serializer = User_Seria(user,data=data["updated_data"],partial=True)
                if serializer.is_valid():
                    serializer.save()
                    ...
                    ...
```
Must take attention to the submission format in the request.
```json
{
    "id":"5",
    "password":"ahmad12345678",
    "updated_data":{
        "number":"0978634243"
    }
}
```

4- Account Delete(DELETE method):
```python
#DELETE
url('delete_account',views.delete_account,name='delete_account'),
```
This process permanently deletes user data from the database, preventing future login. 
Entering the password for the account to be deleted is required, and it must be authenticated for this process.
```python
@api_view(['DELETE'])
@permission_classes([IsAuthenticated])
def delete_account(request):
    ...
    ...
```

5- Password Change(POST method):
```python
#POST
url('change_password',views.change_password,name='change_password'),
```
This process is the same as user update data, but here the password is sent and confirmed in a specific format.
```json
{
    "id":"5",
    "password":"ahmad12345678",
    "new_password":{
        "password":"ahmad12345",
        "confirm_password":"ahmad12345"
    }
}
```
 Encryption occurs after modification and storage in the database.

 6- User List and Role List(GET methods):
 ```python
 #GET
    url('users_list',views.users_list,name='users_list'),
    url('roles_list',views.roles_list,name='roles_list'),
 ```
 Here, all basic user data is returned as a list.
 and all roles which added to the Role table.

 7- Admin Promoting(POST method):
 ```python
  url('promote_to_admin',views.promote_to_admin,name='promote_to_admin'),
]
```
This method allows a user to become an Admin by being promoted from another Admin. No one has the authority to use this method except those who have met the following pernissions.
```python
@api_view(['POST'])
@permission_classes([IsAdmin])
def promote_to_admin(request):
    if request.method=='POST':
        ...
        ...
```
 Note that a permissions file has been added to grant certain specific permissions.
 ```python
class IsAdmin(BaseException):
    @permission_classes([IsAuthenticated])
    def has_permission(self,request,view):
        return request.user.userprofile.roles.filter(role_name='Admin').exists()
 ```
 