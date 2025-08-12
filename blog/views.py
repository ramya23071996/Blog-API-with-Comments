from rest_framework import generics
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.shortcuts import get_object_or_404

from .models import BlogPost, Comment
from .serializers import BlogPostSerializer, CommentSerializer

# CBVs for BlogPost (ListCreate, RetrieveUpdateDestroy)
class BlogPostListCreateAPIView(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all().order_by('-published_date')
    serializer_class = BlogPostSerializer

class BlogPostRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

# Optional: create/list comments globally
class CommentListCreateAPIView(generics.ListCreateAPIView):
    queryset = Comment.objects.all().order_by('-created_at')
    serializer_class = CommentSerializer

# FBV to return all comments for a specific blog post
@api_view(['GET'])
def post_comments(request, pk):
    """
    Retrieve all comments for BlogPost with primary key `pk`.
    """
    post = get_object_or_404(BlogPost, pk=pk)
    comments = post.comments.all().order_by('-created_at')
    serializer = CommentSerializer(comments, many=True)
    return Response(serializer.data)
