import httpx

# Exemple de client pour appeler un service externe (ex: notification-service)

class ExternalServiceClient:
    def __init__(self, base_url: str):
        self.base_url = base_url

    async def post(self, endpoint: str, payload: dict):
        async with httpx.AsyncClient() as client:
            response = await client.post(f"{self.base_url}{endpoint}", json=payload)
            response.raise_for_status()
            return response.json()