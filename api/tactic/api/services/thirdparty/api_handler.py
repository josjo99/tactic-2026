from typing import Union, Optional, Dict, Any
import requests
import logging
import urllib3

# Disable SSL warnings
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


class ApiHandler:
    def __init__(self, base_url=None):
        """
        Initialize the API handler.

        Args:
            base_url: Base URL for API endpoints (optional)
            auth_token: Authorization token for API requests (optional)
        """
        self.base_url = base_url
        self.headers = {}

        self.session = requests.Session()
        self.session.headers.update(self.headers)
        self.logger = logging.getLogger(__name__)

    def set_authorization(self, token: str, token_type: str = "Bearer") -> None:
        """
        Set or update the authorization header.

        Args:
            token: Authorization token
            token_type: Type of token (default: "Bearer")
        """
        self.headers["Authorization"] = f"{token_type} {token}"
        self.session.headers.update({"Authorization": self.headers["Authorization"]})

    def update_headers(self, headers: Dict[str, str]) -> None:
        """
        Update request headers.

        Args:
            headers: Dictionary of headers to add/update
        """
        self.headers.update(headers)
        self.session.headers.update(headers)

    def _build_url(self, endpoint: str) -> str:
        """
        Build full URL from base URL and endpoint.

        Args:
            endpoint: API endpoint

        Returns:
            Full URL
        """
        if self.base_url:
            return f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
        return endpoint

    def post(
        self, endpoint, data, files=None, additional_headers=None, timeout: int = 60
    ):
        """
        Make a POST request.

        Args:
            endpoint: API endpoint or full URL
            data: Form data to send (optional)
            json: JSON data to send (optional)
            additional_headers: Additional headers for this request only
            timeout: Request timeout in seconds
            verify: Whether to verify SSL certificates

        Returns:
            JSON response as dictionary

        Raises:
            requests.exceptions.RequestException: If request fails
        """
        url = self._build_url(endpoint)
        headers = self.headers.copy()

        if additional_headers:
            headers.update(additional_headers)

        try:
            if files is not None:
                response = self.session.post(
                    url,
                    headers=headers,
                    data=data,
                    files=files,
                    timeout=timeout,
                    verify=False,
                )
            else:
                response = self.session.post(
                    url, headers=headers, data=data, timeout=timeout, verify=False
                )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            self.logger.error(f"POST request failed: {url} - {str(e)}")
            raise

    def get(
        self,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        additional_headers: Optional[Dict[str, str]] = None,
        timeout: int = 30,
        verify: bool = True,
    ) -> Dict[str, Any]:
        """
        Make a GET request.

        Args:
            endpoint: API endpoint or full URL
            params: Query parameters (optional)
            additional_headers: Additional headers for this request only
            timeout: Request timeout in seconds
            verify: Whether to verify SSL certificates

        Returns:
            JSON response as dictionary
        """
        url = self._build_url(endpoint)
        headers = self.headers.copy()

        if additional_headers:
            headers.update(additional_headers)

        try:
            response = self.session.get(
                url, headers=headers, params=params, timeout=timeout, verify=False
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            self.logger.error(f"GET request failed: {url} - {str(e)}")
            raise

    def put(
        self,
        endpoint: str,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        additional_headers: Optional[Dict[str, str]] = None,
        timeout: int = 30,
        verify: bool = True,
    ) -> Dict[str, Any]:
        """Make a PUT request."""
        url = self._build_url(endpoint)
        headers = self.headers.copy()

        if additional_headers:
            headers.update(additional_headers)

        try:
            response = self.session.put(
                url,
                headers=headers,
                data=data,
                json=json,
                timeout=timeout,
                verify=False,
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            self.logger.error(f"PUT request failed: {url} - {str(e)}")
            raise

    def delete(
        self,
        endpoint: str,
        additional_headers: Optional[Dict[str, str]] = None,
        timeout: int = 30,
        verify: bool = True,
    ) -> Dict[str, Any]:
        """Make a DELETE request."""
        url = self._build_url(endpoint)
        headers = self.headers.copy()

        if additional_headers:
            headers.update(additional_headers)

        try:
            response = self.session.delete(
                url, headers=headers, timeout=timeout, verify=False
            )
            response.raise_for_status()
            return response.json()

        except requests.exceptions.RequestException as e:
            self.logger.error(f"DELETE request failed: {url} - {str(e)}")
            raise

    def close(self) -> None:
        """Close the session."""
        self.session.close()

    def __enter__(self):
        """Context manager entry."""
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
