from django.contrib import admin
from django.urls import path
from myproject.views import index, create, post, update_post, delete_post, register, login, reset_password

urlpatterns = [
    path('manage/', admin.site.urls),
    path('', index, name='index'),
    path('create/', create, name='create'),
    path('post/', post, name='post'),
    path('update_post/', update_post, name='update_post'),
    path('delete_post/', delete_post, name='delete_post'),
    path('register/', register, name='register'),
    path('login/', login, name='login'),
    path('reset_password', reset_password, name='reset_password')
]