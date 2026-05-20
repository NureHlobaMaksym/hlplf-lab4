import django_filters

from posts.models import Post


class PostFilter(django_filters.FilterSet):
    created_from = django_filters.IsoDateTimeFilter(field_name="created_at", lookup_expr="gte")
    created_to = django_filters.IsoDateTimeFilter(field_name="created_at", lookup_expr="lte")
    author = django_filters.CharFilter(field_name="author__username", lookup_expr="icontains")
    is_published = django_filters.BooleanFilter(field_name="is_published")

    class Meta:
        model = Post
        fields = ("author", "is_published", "created_from", "created_to")
