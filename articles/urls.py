from django.urls import path

from .views import *

urlpatterns = [
    path('', HomeView.as_view(),name="home"),
    path('articles/', ArticleView.as_view(),name='articles'),
    path('create/', ArticleCreateView.as_view(),name='create'),
    path('login/',LoginView.as_view, name="login"),
     
]
