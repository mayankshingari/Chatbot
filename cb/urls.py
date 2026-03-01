from django.urls import path
from .views import ChatAPI,Register,SignIn,SignOut

urlpatterns = [
    path("chat/", ChatAPI.as_view(), name="chat-api"),
    path('register/', Register.as_view(), name="register"),
    path('login/', SignIn.as_view(), name="login"),
    path('logout/', SignOut.as_view(), name="logout"),
]