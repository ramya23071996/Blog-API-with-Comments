from django.contrib import admin
from django.urls import path
from blog import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/posts/', views.BlogPostListCreateAPIView.as_view(), name='post-list-create'),
    path('api/posts/<int:pk>/', views.BlogPostRetrieveUpdateDestroyAPIView.as_view(), name='post-detail'),
    path('api/posts/<int:pk>/comments/', views.post_comments, name='post-comments'),
    path('api/comments/', views.CommentListCreateAPIView.as_view(), name='comment-list-create'),
]
