from django_filters.rest_framework import DjangoFilterBackend


class HiddenDjangoFilterBackend(DjangoFilterBackend):
    def get_schema_operation_parameters(self, view):
        return []

    def get_schema_fields(self, view):
        return []
