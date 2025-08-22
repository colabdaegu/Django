from django.urls import path
from . import views

urlpatterns = [
	path('', views.BookmarkLV, name='index'),
	path('<int:id>/', views.BookmarkDV, name='detail'),
]