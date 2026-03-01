from django.urls import path
from .views import about, home

urlpatterns = [
    path('', home, name='home'),
    path('about/', about.as_view(), name='about'), # as_view() is used to convert the class-based view into a function-based view [calable view].
]