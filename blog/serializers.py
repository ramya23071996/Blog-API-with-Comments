from rest_framework import serializers
from rest_framework.validators import UniqueValidator
from .models import BlogPost, Comment

class BlogPostSerializer(serializers.ModelSerializer):
    # explicit UniqueValidator to return a clear validation error before DB integrity error
    title = serializers.CharField(
        max_length=255,
        validators=[
            UniqueValidator(
                queryset=BlogPost.objects.all(),
                message="A post with this title already exists."
            )
        ]
    )

    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'content', 'author', 'published_date']
        read_only_fields = ['id', 'published_date']

class CommentSerializer(serializers.ModelSerializer):
    # require a blog_post PK when creating a comment
    blog_post = serializers.PrimaryKeyRelatedField(queryset=BlogPost.objects.all())
    comment_text = serializers.CharField(allow_blank=False, trim_whitespace=True)

    class Meta:
        model = Comment
        fields = ['id', 'blog_post', 'commenter', 'comment_text', 'created_at']
        read_only_fields = ['id', 'created_at']
