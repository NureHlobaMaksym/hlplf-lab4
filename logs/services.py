from django.http import HttpRequest, HttpResponse

from config.settings.components.constants import REQUEST_LOG_BODY_LIMIT
from logs.models import RequestLog


def get_client_ip(request: HttpRequest) -> str | None:
    forwarded_for = request.META.get("HTTP_X_FORWARDED_FOR")
    if forwarded_for:
        return forwarded_for.split(",")[0].strip()
    return request.META.get("REMOTE_ADDR")


def get_request_body(request: HttpRequest) -> str:
    if not request.body:
        return ""
    return request.body.decode("utf-8", errors="ignore")[:REQUEST_LOG_BODY_LIMIT]


def create_request_log(*, request: HttpRequest, response: HttpResponse, duration_ms: int) -> RequestLog:
    user = request.user if getattr(request, "user", None) and request.user.is_authenticated else None
    return RequestLog.objects.create(
        user=user,
        method=request.method,
        path=request.path,
        status_code=response.status_code,
        status_text=getattr(response, "reason_phrase", ""),
        ip_address=get_client_ip(request),
        user_agent=request.META.get("HTTP_USER_AGENT", ""),
        query_params=dict(request.GET),
        request_body=get_request_body(request),
        duration_ms=duration_ms,
    )
