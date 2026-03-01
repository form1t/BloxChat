from django.urls import path
from . import views

from django.urls import path
from . import views

urlpatterns = [
    path('', views.posts_all, name='main'),
    path('index/', views.index_view, name='index'), # main menu after login
    path('profile/', views.profile_view, name='profile'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('add_post/', views.add_post, name='add_post'),
    path('chat/', views.chat, name='chat')
]