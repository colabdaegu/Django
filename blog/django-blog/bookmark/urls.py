from django.urls import path
from bookmark.views import BookmarkLV, BookmarkDV

urlpatterns = [
    path('', BookmarkLV.as_view(), name='index'),  # /bookmark/
    path('<int:pk>/', BookmarkDV.as_view(), name='detail'),  # /bookmark/<pk>/
]