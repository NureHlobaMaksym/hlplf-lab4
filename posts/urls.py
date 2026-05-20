from django.urls import path

from posts.views import CommentCreateAPIView, PostListCreateAPIView

urlpatterns = [
    path("posts/", PostListCreateAPIView.as_view(), name="post-list-create"),
    path("comments/", CommentCreateAPIView.as_view(), name="comment-create"),
]
