from django.urls import path
from . import views


app_name = 'chatapp'


urlpatterns = [
    path('', views.terminal, name='terminal'),
    path('api/chat/', views.get_bot_response, name='chat_api'),
]
