import logging
import requests
import json
import time
from typing import Optional
from django.conf import settings
from api.services.thirdparty.api_handler import ApiHandler

class JulesHandler:
    """
    Jules OAuth authentication handler.
    Manages token acquisition and refresh for the Jules authentication system.
    """

    def __init__(self):
        """
        Initialize the Jules authentication handler.

        Args:
            token_url: URL endpoint for token operations
            api_handler: Optional ApiHandler instance. If not provided, creates a new one.
        """
        self._id_token = None or settings.JULES_BEARER_TOKEN
        self._master_refresh_token = None or settings.JULES_REFRESH_TOKEN
        self._client_id = settings.JULES_CLIENT_ID
        self._redirect_uri = settings.JULES_REDIRECT_URI_FOR_CODE_EXCHANGE
        self._token_url = settings.JULES_TOKEN_URL
        self._api_url = settings.JULES_API_URL
        self._model = settings.JULES_MODEL
        self._api_handler = ApiHandler()
        self._logger = logging.getLogger(__name__)
        self._expiry_time = None

    @property
    def client_id(self):
        return self._client_id

    @property
    def redirect_uri(self):
        return self._redirect_uri

    @property
    def token_url(self):
        return self._token_url

    @property
    def api_handler(self):
        return self._api_handler

    @property
    def logger(self):
        return self._logger

    @property
    def model(self):
        return self._model

    @property
    def api_url(self):
        return self._api_url

    @property
    def id_token(self) -> Optional[str]:
        """Get the current ID token."""
        return self._id_token

    @property
    def expiry_time(self):
        return self._expiry_time

    @property
    def refresh_token(self) -> Optional[str]:
        """Get the current refresh token."""
        return self._master_refresh_token

    def get_tokens(self, authorization_code: str) -> None:
        """
        Exchange authorization code for tokens.

        Args:
            authorization_code: Authorization code received from OAuth flow

        Raises:
            requests.exceptions.RequestException: If token request fails
        """
        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        data = {
            "grant_type": "authorization_code",
            "client_id": self.client_id,
            "code": authorization_code,
            "redirect_uri": self.redirect_uri,
        }

        try:
            tokens = self.api_handler.post(
                self.token_url, data=data, additional_headers=headers
            )
            self._id_token = tokens["id_token"]
            self._master_refresh_token = tokens["refresh_token"]

            self.logger.info("Successfully obtained tokens")

        except requests.exceptions.RequestException as e:
            self.logger.error(f"Failed to get tokens: {str(e)}")
            raise

    def get_refreshed_token(self) -> bool:
        """
        Refresh the ID token using the refresh token.

        Returns:
            bool: True if refresh was successful, False otherwise

        Raises:
            ValueError: If refresh token is not available
        """
        if not self._master_refresh_token:
            raise ValueError(
                "Refresh token is not available. Please authenticate first."
            )

        headers = {"Content-Type": "application/x-www-form-urlencoded"}
        data = {
            "grant_type": "refresh_token",
            "client_id": self.client_id,
            "refresh_token": self.refresh_token,
            "redirect_uri": self.redirect_uri,
        }

        try:
            tokens = self.api_handler.post(
                self.token_url, data=data, additional_headers=headers
            )
            self._id_token = tokens["id_token"]
            self._expiry_time = int(time.time()) + int(tokens["expires_in"])
            self.logger.debug("Successfully refreshed ID token")
            return True

        except requests.exceptions.HTTPError as http_err:
            self.logger.error(f"HTTP error occurred during token refresh: {http_err}")
            return False

        except Exception as err:
            self.logger.error(f"Error occurred during token refresh: {err}")
            return False

    def is_authenticated(self) -> bool:
        """
        Check if the user has valid tokens.

        Returns:
            bool: True if tokens are available
        """
        return (
            all([self._id_token, self._master_refresh_token])
            and self.expiry_time is not None
            and int(time.time()) <= self.expiry_time
        )

    def clear_tokens(self) -> None:
        """Clear all stored tokens."""
        self._id_token = None
        self._master_refresh_token = None
        self._access_token = None
        self.logger.info("Tokens cleared")

    def invoke_model(self, prompt):
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer " + self.id_token,
            "x-api-key": settings.JULES_APIKEY,
        }

        data = {"model": self.model, "prompt": prompt}

        try:
            response = self.api_handler.post(
                self.api_url + "invoke-model",
                additional_headers=headers,
                data=json.dumps(data),
            )
            return response

        except requests.exceptions.HTTPError as http_err:
            print(f"HTTP error occurred: {http_err}")
        except Exception as err:
            print(f"Other error occurred: {err}")
