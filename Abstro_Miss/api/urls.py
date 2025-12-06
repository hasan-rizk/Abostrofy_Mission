from django.urls import include , re_path as url
from . import views

urlpatterns = [
    url('register',views.registration,name='registration'),
    url('login',views.login,name='login'),
    url('delete_account',views.delete_account,name='delete_account'),
    url('update_account',views.update_account,name='update_account'),
    url('change_password',views.change_password,name='change_password'),
    url('users_list',views.users_list,name='users_list'),
    url('roles_list',views.roles_list,name='roles_list'),
    url('promote_to_admin',views.promote_to_admin,name='promote_to_admin'),
]

