import time

from logs.services import create_request_log


class RequestLogMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        started_at = time.perf_counter()
        response = self.get_response(request)
        duration_ms = int((time.perf_counter() - started_at) * 1000)
        try:
            create_request_log(request=request, response=response, duration_ms=duration_ms)
        except Exception:
            pass
        return response
