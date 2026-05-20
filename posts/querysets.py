from django.contrib.postgres.search import SearchQuery, SearchRank, SearchVector
from django.db import models


class PostQuerySet(models.QuerySet):
    def published(self):
        return self.filter(is_published=True)

    def with_related(self):
        return self.select_related("author").prefetch_related("comments", "likes")

    def search(self, query: str):
        if not query:
            return self

        vector = SearchVector("title", weight="A") + SearchVector("content", weight="B")
        search_query = SearchQuery(query)
        return (
            self.annotate(search=vector, rank=SearchRank(vector, search_query))
            .filter(search=search_query)
            .order_by("-rank", "-created_at")
        )
