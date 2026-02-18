"""
Base test class with common test utilities.

Provides:
- Common assertions
- Response validation helpers
- Test data management
"""

import pytest
from typing import Dict, Any, List, Optional
from utilities.validators import ResponseValidator
from utilities.logger import api_logger


class BaseAPITest:
    """
    Base class for API tests.
    
    Provides common utilities and assertion methods.
    """
    
    @staticmethod
    def assert_status_code(response, expected_status_code: int) -> None:
        """
        Assert response status code.
        
        Args:
            response: Response object from APIClient
            expected_status_code: Expected HTTP status code
        """
        actual_status = response[0].status_code
        assert actual_status == expected_status_code, \
            f"Expected status {expected_status_code}, got {actual_status}"
    
    @staticmethod
    def assert_status_code_in(response, expected_status_codes: List[int]) -> None:
        """
        Assert response status code is in list of expected codes.
        
        Args:
            response: Response object from APIClient
            expected_status_codes: List of acceptable HTTP status codes
        """
        actual_status = response[0].status_code
        assert actual_status in expected_status_codes, \
            f"Expected status in {expected_status_codes}, got {actual_status}"
    
    @staticmethod
    def assert_response_time(response, threshold_ms: int) -> None:
        """
        Assert response time is within threshold.
        
        Args:
            response: Response tuple (response_obj, response_time_ms)
            threshold_ms: Maximum acceptable response time in milliseconds
        """
        response_time = response[1]
        assert response_time <= threshold_ms, \
            f"Response time {response_time:.2f}ms exceeds threshold {threshold_ms}ms"
    
    @staticmethod
    def assert_json_response(response) -> Dict[str, Any]:
        """
        Assert response is valid JSON and return parsed data.
        
        Args:
            response: Response tuple from APIClient
            
        Returns:
            Parsed JSON response data
        """
        response_obj = response[0]
        try:
            return response_obj.json()
        except ValueError as e:
            pytest.fail(f"Response is not valid JSON: {str(e)}")
    
    @staticmethod
    def assert_field_exists(data: Dict[str, Any], field_path: str) -> None:
        """
        Assert field exists in response data.
        
        Args:
            data: Response data dictionary
            field_path: Dot-notation path to field (e.g., 'user.profile.name')
        """
        fields = field_path.split('.')
        current = data
        
        for field in fields:
            assert isinstance(current, dict), \
                f"Cannot navigate to '{field_path}': '{current}' is not a dict"
            assert field in current, \
                f"Field '{field_path}' not found in response"
            current = current[field]
    
    @staticmethod
    def assert_field_value(data: Dict[str, Any], field_path: str,
                         expected_value: Any) -> None:
        """
        Assert field value in response data.
        
        Args:
            data: Response data dictionary
            field_path: Dot-notation path to field
            expected_value: Expected field value
        """
        fields = field_path.split('.')
        current = data
        
        for field in fields:
            if isinstance(current, dict):
                current = current.get(field)
            else:
                pytest.fail(f"Cannot navigate to field '{field_path}'")
        
        assert current == expected_value, \
            f"Field '{field_path}' expected '{expected_value}', got '{current}'"
    
    @staticmethod
    def assert_field_not_none(data: Dict[str, Any], field_path: str) -> None:
        """
        Assert field is not None/empty.
        
        Args:
            data: Response data dictionary
            field_path: Dot-notation path to field
        """
        fields = field_path.split('.')
        current = data
        
        for field in fields:
            if isinstance(current, dict):
                current = current.get(field)
            else:
                pytest.fail(f"Cannot navigate to field '{field_path}'")
        
        assert current is not None and current != "", \
            f"Field '{field_path}' is None or empty"
    
    @staticmethod
    def assert_array_length(data: Dict[str, Any], field_path: str,
                          expected_length: int) -> None:
        """
        Assert array field has expected length.
        
        Args:
            data: Response data dictionary
            field_path: Dot-notation path to array field
            expected_length: Expected array length
        """
        fields = field_path.split('.')
        current = data
        
        for field in fields:
            if isinstance(current, dict):
                current = current.get(field)
            else:
                pytest.fail(f"Cannot navigate to field '{field_path}'")
        
        assert isinstance(current, list), \
            f"Field '{field_path}' is not an array"
        assert len(current) == expected_length, \
            f"Field '{field_path}' expected length {expected_length}, got {len(current)}"
    
    @staticmethod
    def assert_response_contains_fields(data: Dict[str, Any],
                                      required_fields: List[str]) -> None:
        """
        Assert response contains all required fields.
        
        Args:
            data: Response data dictionary
            required_fields: List of required field names
        """
        missing_fields = [field for field in required_fields if field not in data]
        
        assert len(missing_fields) == 0, \
            f"Response missing required fields: {missing_fields}"
