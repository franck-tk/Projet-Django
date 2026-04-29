from django.urls import path
from articles.views import about, home

urlpatterns = [
    path('', home, name='articles'),
    path('about/', about, name='articles'),
]

