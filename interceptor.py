class NetworkInterceptor:
    def __init__(self):
        self.requests = []
        self.responses = []

    async def attach(self, page):
        page.on("request", self._on_request)
        page.on("response", self._on_response)

    def _on_request(self, req):
        if any(k in req.url.lower() for k in ["api", "quote", "vehicle"]):
            self.requests.append({
                "url": req.url,
                "method": req.method,
            })

    async def _on_response(self, res):
        try:
            if any(k in res.url.lower() for k in ["api", "quote", "vehicle"]):
                data = await res.json()
                self.responses.append({
                    "url": res.url,
                    "status": res.status,
                    "data": data,
                })
        except:
            pass