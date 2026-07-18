import os

from locust import HttpUser, between, task


class WebsiteUser(HttpUser):
    host = os.getenv("TARGET_HOST", "https://hml.exemplo.com")
    wait_time = between(1, 3)

    @task(5)
    def home(self) -> None:
        with self.client.get(
            "/",
            name="GET /",
            timeout=15,
            catch_response=True,
        ) as response:
            if response.status_code != 200:
                response.failure(
                    f"Status inesperado: {response.status_code}"
                )

    @task(2)
    def healthcheck(self) -> None:
        self.client.get(
            "/health",
            name="GET /health",
            timeout=10,
        )