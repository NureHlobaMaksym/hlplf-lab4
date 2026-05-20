from django.db.models import Count
from drf_yasg import openapi
from drf_yasg.utils import swagger_auto_schema
from rest_framework import generics, permissions
from rest_framework.exceptions import ValidationError

from posts.enums import PostOrderingField, SortDirection
from posts.filters import PostFilter
from posts.models import Comment, Post
from posts.orderings import build_ordering_clause, is_valid_ordering_direction, is_valid_ordering_field
from posts.serializers import CommentSerializer, PostCreateSerializer, PostListSerializer


class PostListCreateAPIView(generics.ListCreateAPIView):
    filterset_class = PostFilter
    ordering_fields = (
        PostOrderingField.CREATED_AT,
        PostOrderingField.UPDATED_AT,
        PostOrderingField.LIKES_COUNT,
        PostOrderingField.COMMENTS_COUNT,
    )

    @swagger_auto_schema(
        manual_parameters=[
            openapi.Parameter(
                "search",
                openapi.IN_QUERY,
                description="Search posts by title or content.",
                type=openapi.TYPE_STRING,
            ),
            openapi.Parameter(
                "ordering",
                openapi.IN_QUERY,
                description="Sort posts by field.",
                type=openapi.TYPE_STRING,
                enum=list(PostOrderingField.values),
            ),
            openapi.Parameter(
                "ordering_direction",
                openapi.IN_QUERY,
                description="Sort direction.",
                type=openapi.TYPE_STRING,
                enum=list(SortDirection.values),
            ),
        ]
    )
    def get(self, request, *args, **kwargs):
        return super().get(request, *args, **kwargs)

    def get_queryset(self):
        search_query = self.request.query_params.get("search", "").strip()
        if not search_query:
            search_query = self.request.query_params.get("q", "").strip()
        ordering_field = self.request.query_params.get("ordering", PostOrderingField.CREATED_AT)
        ordering_direction = self.request.query_params.get("ordering_direction", SortDirection.DESC)

        if not is_valid_ordering_field(ordering_field):
            raise ValidationError(
                {
                    "ordering": (
                        "Invalid ordering field. "
                        f"Allowed values: {', '.join(PostOrderingField.values)}."
                    )
                }
            )

        if not is_valid_ordering_direction(ordering_direction):
            raise ValidationError(
                {
                    "ordering_direction": (
                        "Invalid ordering direction. "
                        f"Allowed values: {', '.join(SortDirection.values)}."
                    )
                }
            )

        queryset = (
            Post.objects.with_related()
            .annotate(comments_count=Count("comments", distinct=True))
            .annotate(likes_count=Count("likes", distinct=True))
        )
        if not self.request.user.is_authenticated or not self.request.user.is_staff:
            queryset = queryset.published()
        return queryset.search(search_query).order_by(build_ordering_clause(ordering_field, ordering_direction))

    def get_serializer_class(self):
        if self.request.method == "POST":
            return PostCreateSerializer
        return PostListSerializer

    def get_permissions(self):
        if self.request.method == "POST":
            return [permissions.IsAuthenticated()]
        return [permissions.AllowAny()]


class CommentCreateAPIView(generics.CreateAPIView):
    queryset = Comment.objects.select_related("author", "post")
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]
