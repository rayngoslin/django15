from django.urls import path
from .views import review_list, add_review, register

urlpatterns = [
    path('', review_list, name='review_list'),
    path('add/', add_review, name='add_review'),
    path('accounts/register/', register, name='register'),
]