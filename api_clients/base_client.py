"""
Base API Client for API Testing Framework.

Provides:
- Reusable request wrapper with common functionality
- Request/response logging
- Error handling
- Retry logic
- Header management
- Authentication support
"""

import time
from typing import Any, Dict, Optional, Union, Tuple
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from utilities.logger import APILogger
from config.settings import Settings


class APIClient:
    """
    Base API Client for making HTTP requests.
    
    Features:
    - Centralized request handling
    - Automatic logging of requests/responses
    - Timeout management
    - Proxy support
    - Custom headers
    - Authentication token support
    """
    
    def __init__(self, base_url: str = None, timeout: int = None,
                 auth_token: str = None):
        """
        Initialize API Client.
        
        Args:
            base_url: Base URL for API requests
            timeout: Request timeout in seconds
            auth_token: Authentication token for Bearer token auth
        """
        self.base_url = base_url or Settings.API.BASE_URL
        self.timeout = timeout or Settings.API.REQUEST_TIMEOUT
        self.auth_token = auth_token or Settings.API.AUTH_TOKEN
        
        self.session = self._create_session()
        self.logger = APILogger(__name__)
        self.default_headers = self._get_default_headers()
    
    def _create_session(self) -> requests.Session:
        """
        Create requests session with retry strategy.
        
        Returns:
            Configured requests.Session instance
        """
        session = requests.Session()
        
        # Configure retry strategy
        retry_strategy = Retry(
            total=3,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
            allowed_methods=['GET', 'POST', 'PUT', 'DELETE', 'PATCH', 'HEAD', 'OPTIONS']
        )
        
        adapter = HTTPAdapter(max_retries=retry_strategy)
        session.mount('http://', adapter)
        session.mount('https://', adapter)
        
        # Configure proxy if enabled
        if Settings.API.PROXIES:
            session.proxies.update(Settings.API.PROXIES)
        
        return session
    
    def _get_default_headers(self) -> Dict[str, str]:
        """
        Get default headers for all requests.
        
        Returns:
            Dictionary of default headers
        """
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'User-Agent': 'APITestingFramework/1.0',
        }
        
        # Add authentication header if token provided
        if self.auth_token:
            headers['Authorization'] = f'Bearer {self.auth_token}'
        
        return headers
    
    def _prepare_url(self, endpoint: str) -> str:
        """
        Prepare full URL from endpoint.
        
        Args:
            endpoint: API endpoint path
            
        Returns:
            Full URL
        """
        if endpoint.startswith('http://') or endpoint.startswith('https://'):
            return endpoint
        
        # Remove leading slash from endpoint and trailing slash from base_url
        endpoint = endpoint.lstrip('/')
        base_url = self.base_url.rstrip('/')
        
        return f"{base_url}/{endpoint}"
    
    def _prepare_headers(self, custom_headers: Dict[str, str] = None) -> Dict[str, str]:
        """
        Merge default headers with custom headers.
        
        Args:
            custom_headers: Custom headers to add/override
            
        Returns:
            Merged headers dictionary
        """
        headers = self.default_headers.copy()
        if custom_headers:
            headers.update(custom_headers)
        return headers
    
    def _make_request(self, method: str, endpoint: str,
                     headers: Dict[str, str] = None,
                     params: Dict[str, Any] = None,
                     data: Union[Dict, str] = None,
                     json_data: Dict[str, Any] = None) -> Tuple[requests.Response, float]:
        """
        Make HTTP request and capture response time.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint
            headers: Custom headers
            params: Query parameters
            data: Request body (form data)
            json_data: Request body (JSON)
            
        Returns:
            Tuple of (response, response_time_ms)
        """
        url = self._prepare_url(endpoint)
        headers = self._prepare_headers(headers)
        
        # Log request
        self.logger.log_request(method, url, headers, params, json_data or data)
        
        try:
            # Make request and capture timing
            start_time = time.time()
            
            response = self.session.request(
                method=method,
                url=url,
                headers=headers,
                params=params,
                data=data,
                json=json_data,
                timeout=self.timeout,
                allow_redirects=True,
            )
            
            response_time = (time.time() - start_time) * 1000  # Convert to milliseconds
            
            # Log response
            try:
                response_data = response.json()
            except:
                response_data = response.text
            
            self.logger.log_response(response.status_code, response_time, response_data)
            
            return response, response_time
        except requests.exceptions.RequestException as e:
            self.logger.logger.error(f"Request failed: {str(e)}")
            raise
    
    def get(self, endpoint: str, headers: Dict[str, str] = None,
           params: Dict[str, Any] = None) -> Tuple[requests.Response, float]:
        """
        Make GET request.
        
        Args:
            endpoint: API endpoint
            headers: Custom headers
            params: Query parameters
            
        Returns:
            Tuple of (response, response_time_ms)
        """
        return self._make_request('GET', endpoint, headers=headers, params=params)
    
    def post(self, endpoint: str, headers: Dict[str, str] = None,
            params: Dict[str, Any] = None, data: Dict[str, Any] = None) -> Tuple[requests.Response, float]:
        """
        Make POST request.
        
        Args:
            endpoint: API endpoint
            headers: Custom headers
            params: Query parameters
            data: Request body as dictionary
            
        Returns:
            Tuple of (response, response_time_ms)
        """
        return self._make_request('POST', endpoint, headers=headers, params=params,
                                json_data=data)
    
    def put(self, endpoint: str, headers: Dict[str, str] = None,
           params: Dict[str, Any] = None, data: Dict[str, Any] = None) -> Tuple[requests.Response, float]:
        """
        Make PUT request.
        
        Args:
            endpoint: API endpoint
            headers: Custom headers
            params: Query parameters
            data: Request body as dictionary
            
        Returns:
            Tuple of (response, response_time_ms)
        """
        return self._make_request('PUT', endpoint, headers=headers, params=params,
                                json_data=data)
    
    def patch(self, endpoint: str, headers: Dict[str, str] = None,
             params: Dict[str, Any] = None, data: Dict[str, Any] = None) -> Tuple[requests.Response, float]:
        """
        Make PATCH request.
        
        Args:
            endpoint: API endpoint
            headers: Custom headers
            params: Query parameters
            data: Request body as dictionary
            
        Returns:
            Tuple of (response, response_time_ms)
        """
        return self._make_request('PATCH', endpoint, headers=headers, params=params,
                                json_data=data)
    
    def delete(self, endpoint: str, headers: Dict[str, str] = None,
              params: Dict[str, Any] = None) -> Tuple[requests.Response, float]:
        """
        Make DELETE request.
        
        Args:
            endpoint: API endpoint
            headers: Custom headers
            params: Query parameters
            
        Returns:
            Tuple of (response, response_time_ms)
        """
        return self._make_request('DELETE', endpoint, headers=headers, params=params)
    
    def request(self, method: str, endpoint: str, headers: Dict[str, str] = None,
               params: Dict[str, Any] = None, data: Dict[str, Any] = None) -> Tuple[requests.Response, float]:
        """
        Make generic HTTP request.
        
        Args:
            method: HTTP method
            endpoint: API endpoint
            headers: Custom headers
            params: Query parameters
            data: Request body
            
        Returns:
            Tuple of (response, response_time_ms)
        """
        return self._make_request(method, endpoint, headers=headers, params=params,
                                json_data=data)
    
    def set_auth_token(self, token: str) -> None:
        """
        Set authentication token for subsequent requests.
        
        Args:
            token: Authentication token
        """
        self.auth_token = token
        self.default_headers['Authorization'] = f'Bearer {token}'
    
    def set_custom_header(self, header_name: str, header_value: str) -> None:
        """
        Set custom header for all subsequent requests.
        
        Args:
            header_name: Header name
            header_value: Header value
        """
        self.default_headers[header_name] = header_value
    
    def remove_custom_header(self, header_name: str) -> None:
        """
        Remove custom header.
        
        Args:
            header_name: Header name to remove
        """
        self.default_headers.pop(header_name, None)
    
    def close(self) -> None:
        """Close session and cleanup resources."""
        self.session.close()
    
    def __enter__(self):
        """Context manager entry."""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit."""
        self.close()
