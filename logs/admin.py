from django.contrib import admin

from logs.models import RequestLog


@admin.register(RequestLog)
class RequestLogAdmin(admin.ModelAdmin):
    list_display = ("id", "method", "path", "status_code", "user", "duration_ms", "created_at")
    list_filter = ("method", "status_code", "created_at")
    search_fields = ("path", "user__username", "ip_address", "user_agent")
    readonly_fields = (
        "user",
        "method",
        "path",
        "status_code",
        "status_text",
        "ip_address",
        "user_agent",
        "query_params",
        "request_body",
        "duration_ms",
        "created_at",
    )

    def has_add_permission(self, request):
        return False

    def has_change_permission(self, request, obj=None):
        return False

    def has_delete_permission(self, request, obj=None):
        return False

    def has_view_permission(self, request, obj=None):
        return request.user.is_staff

# Register your models here.
