import unittest

from fastapi.testclient import TestClient

from backend.auth import require_user
from backend.main import app


class AccessTests(unittest.TestCase):
    def test_access(self):
        client = TestClient(app)
        body = {"area": 1000, "bedrooms": 2}
        self.assertEqual(client.get("/health").status_code, 200)
        self.assertEqual(client.post("/predict", json=body).status_code, 401)
        app.dependency_overrides[require_user] = lambda: "test_user"
        self.addCleanup(app.dependency_overrides.clear)
        self.assertEqual(client.post("/predict", json=body).json(), {"price": 5400000})
