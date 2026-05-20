from config.settings.components.constants import DEFAULT_MAX_PAGE_SIZE, DEFAULT_PAGE_SIZE

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": [
        "rest_framework.authentication.SessionAuthentication",
        "rest_framework.authentication.BasicAuthentication",
    ],
    "DEFAULT_PERMISSION_CLASSES": [
        "rest_framework.permissions.IsAuthenticatedOrReadOnly",
    ],
    "DEFAULT_FILTER_BACKENDS": [
        "config.api_filters.HiddenDjangoFilterBackend",
    ],
    "DEFAULT_PAGINATION_CLASS": "config.pagination.DefaultPageNumberPagination",
    "PAGE_SIZE": DEFAULT_PAGE_SIZE,
}

SWAGGER_SETTINGS = {
    "USE_SESSION_AUTH": True,
    "DOC_EXPANSION": "list",
    "DEFAULT_MODEL_RENDERING": "example",
}
