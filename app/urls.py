
from django.urls import path
from . import views

urlpatterns = [
    path('profile/<str:name>/<int:year>/', views.profile_view),
    path('books/', views.book_list_view),
    path('books/<str:title>/', views.book_detail_view, name='book_detail'),
    path('error/cause/', views.cause_error_view, name='cause_error'),
]