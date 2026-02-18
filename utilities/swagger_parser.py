"""
Swagger/OpenAPI Parser for API Testing Framework.

Parses Swagger/OpenAPI JSON specifications and extracts:
- Available endpoints
- Request/response schemas
- Parameter definitions
- Authentication requirements
"""

import json
from typing import Dict, List, Any, Optional
from pathlib import Path
import requests

from utilities.logger import logger
from config.settings import Settings


class SwaggerParser:
    """
    Parser for Swagger/OpenAPI specifications.
    
    Extracts endpoint information and generates API client methods.
    """
    
    def __init__(self, swagger_url: str = None, spec_file: str = None):
        """
        Initialize Swagger parser.
        
        Args:
            swagger_url: URL to Swagger JSON endpoint
            spec_file: Path to local Swagger JSON file
            
        Raises:
            ValueError: If neither URL nor file provided
        """
        self.swagger_url = swagger_url or Settings.API.SWAGGER_URL
        self.spec_file = spec_file
        self.spec = None
        self.endpoints = {}
        
        self._load_spec()
    
    def _load_spec(self) -> None:
        """Load Swagger specification from URL or file."""
        try:
            if self.spec_file:
                with open(self.spec_file, 'r', encoding='utf-8') as f:
                    self.spec = json.load(f)
                logger.info(f"Loaded Swagger spec from file: {self.spec_file}")
            else:
                response = requests.get(self.swagger_url, timeout=Settings.API.REQUEST_TIMEOUT)
                response.raise_for_status()
                self.spec = response.json()
                logger.info(f"Loaded Swagger spec from URL: {self.swagger_url}")
        except Exception as e:
            logger.error(f"Failed to load Swagger spec: {str(e)}")
            raise
    
    def parse_endpoints(self) -> Dict[str, Dict[str, Any]]:
        """
        Parse all endpoints from Swagger specification.
        
        Returns:
            Dictionary of endpoints with their details
        """
        self.endpoints = {}
        paths = self.spec.get('paths', {})
        
        for path, methods in paths.items():
            for method, details in methods.items():
                if method.lower() in ['get', 'post', 'put', 'delete', 'patch']:
                    endpoint_key = f"{method.upper()} {path}"
                    self.endpoints[endpoint_key] = self._extract_endpoint_details(
                        path, method, details
                    )
        
        logger.info(f"Parsed {len(self.endpoints)} endpoints from Swagger spec")
        return self.endpoints
    
    def _extract_endpoint_details(self, path: str, method: str,
                                 details: Dict) -> Dict[str, Any]:
        """
        Extract detailed information for an endpoint.
        
        Args:
            path: API path
            method: HTTP method
            details: Endpoint details from Swagger spec
            
        Returns:
            Dictionary with extracted endpoint details
        """
        return {
            'path': path,
            'method': method.lower(),
            'summary': details.get('summary', ''),
            'description': details.get('description', ''),
            'tags': details.get('tags', []),
            'parameters': self._extract_parameters(details.get('parameters', [])),
            'request_body': self._extract_request_body(details.get('requestBody', {})),
            'responses': self._extract_responses(details.get('responses', {})),
            'security': details.get('security', []),
        }
    
    def _extract_parameters(self, parameters: List[Dict]) -> Dict[str, Dict]:
        """
        Extract parameter definitions.
        
        Args:
            parameters: List of parameters from Swagger spec
            
        Returns:
            Dictionary of parameters organized by type
        """
        params = {
            'path': {},
            'query': {},
            'header': {},
            'cookie': {}
        }
        
        for param in parameters:
            param_in = param.get('in', 'query')
            param_name = param.get('name', '')
            
            if param_in in params:
                params[param_in][param_name] = {
                    'required': param.get('required', False),
                    'type': param.get('schema', {}).get('type', 'string'),
                    'description': param.get('description', ''),
                }
        
        return params
    
    def _extract_request_body(self, request_body: Dict) -> Optional[Dict]:
        """
        Extract request body schema.
        
        Args:
            request_body: Request body definition from Swagger spec
            
        Returns:
            Dictionary with request body details or None
        """
        if not request_body:
            return None
        
        content = request_body.get('content', {})
        schema = None
        
        # Try to find JSON schema first
        if 'application/json' in content:
            schema = content['application/json'].get('schema', {})
        else:
            # Use first available content type
            for content_type, content_details in content.items():
                schema = content_details.get('schema', {})
                break
        
        return {
            'required': request_body.get('required', False),
            'schema': schema,
        } if schema else None
    
    def _extract_responses(self, responses: Dict) -> Dict[str, Dict]:
        """
        Extract response schema definitions.
        
        Args:
            responses: Response definitions from Swagger spec
            
        Returns:
            Dictionary of response schemas by status code
        """
        response_schemas = {}
        
        for status_code, response_data in responses.items():
            content = response_data.get('content', {})
            description = response_data.get('description', '')
            
            schema = None
            if 'application/json' in content:
                schema = content['application/json'].get('schema', {})
            
            response_schemas[status_code] = {
                'description': description,
                'schema': schema,
            }
        
        return response_schemas
    
    def get_endpoint(self, method: str, path: str) -> Optional[Dict[str, Any]]:
        """
        Get specific endpoint details.
        
        Args:
            method: HTTP method (GET, POST, etc.)
            path: API path
            
        Returns:
            Endpoint details or None if not found
        """
        key = f"{method.upper()} {path}"
        return self.endpoints.get(key)
    
    def get_endpoints_by_tag(self, tag: str) -> Dict[str, Dict[str, Any]]:
        """
        Get all endpoints with a specific tag.
        
        Args:
            tag: Tag name
            
        Returns:
            Dictionary of endpoints with the specified tag
        """
        return {
            key: endpoint for key, endpoint in self.endpoints.items()
            if tag in endpoint.get('tags', [])
        }
    
    def get_api_info(self) -> Dict[str, str]:
        """
        Get API information from Swagger spec.
        
        Returns:
            Dictionary with API title, version, and description
        """
        info = self.spec.get('info', {})
        return {
            'title': info.get('title', 'Unknown'),
            'version': info.get('version', 'Unknown'),
            'description': info.get('description', ''),
        }
    
    def get_base_path(self) -> str:
        """
        Get API base path.
        
        Returns:
            Base path string or empty string
        """
        # OpenAPI 3.0 uses servers, Swagger 2.0 uses basePath
        if 'servers' in self.spec:
            return self.spec['servers'][0].get('url', '')
        
        return self.spec.get('basePath', '')
    
    def export_endpoints(self, output_file: str = None) -> str:
        """
        Export parsed endpoints to JSON file.
        
        Args:
            output_file: Path to output file
            
        Returns:
            Path to exported file
        """
        if not output_file:
            output_file = str(Settings.TEST.REPORTS_PATH / 'endpoints.json')
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(self.endpoints, f, indent=2)
        
        logger.info(f"Exported {len(self.endpoints)} endpoints to {output_file}")
        return output_file
