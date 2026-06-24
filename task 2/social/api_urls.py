from django.urls import path
from . import api_views

urlpatterns = [
    path('api/posts/', api_views.api_post_list_create, name='api_post_list_create'),
    path('api/posts/<int:pk>/', api_views.api_post_detail, name='api_post_detail'),
    path('api/posts/<int:pk>/comments/', api_views.api_post_comments, name='api_post_comments'),
    path('api/posts/<int:pk>/like/', api_views.api_post_like, name='api_post_like'),
    path('api/follow/<str:username>/', api_views.api_follow_toggle, name='api_follow_toggle'),
    path('api/feed/', api_views.api_feed, name='api_feed'),
]
