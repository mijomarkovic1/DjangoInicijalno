from django.urls import path
from . import views

urlpatterns = [
    path('create-test-user/', views.create_test_user, name='create_test_user')
]