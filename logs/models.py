from django.conf import settings
from django.db import models

from logs.constants import MAX_METHOD_LENGTH, MAX_PATH_LENGTH, MAX_STATUS_TEXT_LENGTH


class RequestLog(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="request_logs",
    )
    method = models.CharField(max_length=MAX_METHOD_LENGTH)
    path = models.CharField(max_length=MAX_PATH_LENGTH)
    status_code = models.PositiveSmallIntegerField()
    status_text = models.CharField(max_length=MAX_STATUS_TEXT_LENGTH)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True)
    query_params = models.JSONField(default=dict, blank=True)
    request_body = models.TextField(blank=True)
    duration_ms = models.PositiveIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["path", "created_at"]),
            models.Index(fields=["status_code", "created_at"]),
            models.Index(fields=["method", "created_at"]),
        ]

    def __str__(self) -> str:
        return f"{self.method} {self.path} [{self.status_code}]"
