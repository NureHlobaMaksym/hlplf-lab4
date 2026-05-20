from rest_framework import serializers

from posts.models import Comment, Post
from posts.services import create_comment, create_post
from posts.validators import validate_not_blank


class PostListSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)
    comments_count = serializers.IntegerField(read_only=True)
    likes_count = serializers.IntegerField(read_only=True)

    class Meta:
        model = Post
        fields = (
            "id",
            "title",
            "content",
            "author",
            "is_published",
            "comments_count",
            "likes_count",
            "created_at",
            "updated_at",
        )


class PostCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Post
        fields = ("title", "content", "is_published")

    def validate_title(self, value):
        return validate_not_blank(value, "Title")

    def validate_content(self, value):
        return validate_not_blank(value, "Content")

    def create(self, validated_data):
        return create_post(author=self.context["request"].user, **validated_data)


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.CharField(source="author.username", read_only=True)

    class Meta:
        model = Comment
        fields = ("id", "post", "author", "content", "created_at", "updated_at")
        read_only_fields = ("id", "author", "created_at", "updated_at")

    def validate_content(self, value):
        return validate_not_blank(value, "Comment")

    def validate_post(self, value):
        request = self.context["request"]
        if value.is_published:
            return value
        if request.user.is_staff or value.author_id == request.user.id:
            return value
        raise serializers.ValidationError("You cannot comment on an unpublished post.")

    def create(self, validated_data):
        return create_comment(author=self.context["request"].user, **validated_data)
