from django.contrib import admin
from django.urls import path
from posts import views
from .api_views import PostListCreateAPIView, CommentListCreateAPIView, LikePostAPI
urlpatterns=[
    path('',views.home_view,name='home'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('post/<int:id>/like/', views.toggle_like, name='toggle_like'),
    path('post/<int:id>/comment/', views.add_comment, name='add_comment'),
    path('post/<int:id>/',views.post_delete,name='post_delete'),  
    path('trash/',views.trash_view,name='trash_view'),
    path('restore/<int:id>/',views.restore_post,name='restore_post'),
    path('permanent_delete/<int:id>/',views.permanent_delete,name='permanent_delete'),
    path('post_detail/<int:id>/',views.post_detail,name='post_detail'),
    path('post_edit/<int:id>/',views.post_edit,name='post_edit'),
    path('api/posts/', PostListCreateAPIView.as_view()),
    path('api/posts/<int:post_id>/comments/', CommentListCreateAPIView.as_view()),
    path('api/posts/<int:pk>/like/', LikePostAPI.as_view()), 
]