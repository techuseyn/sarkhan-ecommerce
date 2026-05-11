import json
from datetime import datetime
from starlette.middleware.base import BaseHTTPMiddleware


class ActivityLogger(BaseHTTPMiddleware):

    async def dispatch(self, request, call_next):
        response = await call_next(request)

        log = {
            "ip": request.client.host,
            "endpoint": request.url.path,
            "method": request.method,
            "status_code": response.status_code,
            "timestamp": datetime.utcnow().isoformat()
        }

        try:
            with open("app/logs/logs.json", "a") as f:
                f.write(json.dumps(log) + "\n")
        except Exception as e:
            print("Logger error:", e)

        return response
