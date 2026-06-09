import requests
from typing import Optional, Dict, Any


class TheHiveClient:
    """Minimal Python client for TheHive API as defined in the Postman collection.

    Implements:
    - GET /api/user/current
    - POST /api/case
    - GET /api/case/{caseId}
    - PATCH /api/case/{caseId}
    """

    def __init__(self, base_url: str = "http://localhost:9000", api_token: Optional[str] = None, timeout: int = 30):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
        if api_token:
            self.set_token(api_token)

    def set_token(self, token: str) -> None:
        """Set bearer token for authorization."""
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def _url(self, path: str) -> str:
        return f"{self.base_url}{path}"

    def get_current_user(self) -> Dict[str, Any]:
        """GET /api/user/current

        Returns the JSON response as a dict.
        """
        resp = self.session.get(self._url("/api/user/current"), timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    def create_case(self, case: Dict[str, Any]) -> Dict[str, Any]:
        """POST /api/case

        `case` should be a dict matching TheHive case payload (title, description, severity, tags, ...)
        Returns the created case JSON (including `id` or `_id`).
        """
        resp = self.session.post(self._url("/api/case"), json=case, timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    def get_case(self, case_id: str) -> Dict[str, Any]:
        """GET /api/case/{caseId}"""
        resp = self.session.get(self._url(f"/api/case/{case_id}"), timeout=self.timeout)
        resp.raise_for_status()
        return resp.json()

    def update_case(self, case_id: str, payload: Dict[str, Any]) -> Dict[str, Any]:
        """PATCH /api/case/{caseId}

        Use to reassign, close, or otherwise update a case.
        Returns the updated case JSON.
        """
        resp = self.session.patch(self._url(f"/api/case/{case_id}"), json=payload, timeout=self.timeout)
        resp.raise_for_status()
        # Some TheHive instances may return an empty body; attempt to parse JSON if present
        if resp.text:
            try:
                return resp.json()
            except ValueError:
                return {"status_code": resp.status_code, "text": resp.text}
        return {"status_code": resp.status_code}
