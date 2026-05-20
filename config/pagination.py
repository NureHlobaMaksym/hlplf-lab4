from rest_framework.pagination import PageNumberPagination

from config.settings.components.constants import DEFAULT_MAX_PAGE_SIZE, DEFAULT_PAGE_SIZE


class DefaultPageNumberPagination(PageNumberPagination):
    page_size = DEFAULT_PAGE_SIZE
    page_size_query_param = "page_size"
    max_page_size = DEFAULT_MAX_PAGE_SIZE
