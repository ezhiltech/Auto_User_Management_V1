"""
Response validators for API Testing Framework.

Provides utilities for validating:
- HTTP status codes
- Response schema against JSON Schema
- Response time performance
- Required fields
- Data types
"""

import time
from typing import Any, Dict, List, Optional, Union
from jsonschema import validate, ValidationError, Draft7Validator
import json

from utilities.logger import api_logger, logger
from config.settings import Settings


class ResponseValidator:
    """
    Validator for API responses.
    
    Validates status codes, schemas, response times, and required fields.
    """
    
    def __init__(self, response: Any, response_time_ms: float):
        """
        Initialize response validator.
        
        Args:
            response: Response object from requests library
            response_time_ms: Response time in milliseconds
        """
        self.response = response
        self.response_time_ms = response_time_ms
        self.validations = []
    
    def validate_status_code(self, expected_status: Union[int, List[int]]) -> bool:
        """
        Validate HTTP status code.
        
        Args:
            expected_status: Expected status code(s)
            
        Returns:
            True if status matches, False otherwise
        """
        expected = expected_status if isinstance(expected_status, list) else [expected_status]
        passed = self.response.status_code in expected
        
        message = f"Status code {self.response.status_code} in {expected}"
        api_logger.log_assertion("Status Code", passed, message)
        
        self.validations.append({
            'assertion': 'status_code',
            'passed': passed,
            'expected': expected,
            'actual': self.response.status_code,
        })
        
        return passed
    
    def validate_response_time(self, threshold_ms: Optional[int] = None) -> bool:
        """
        Validate response time against threshold.
        
        Args:
            threshold_ms: Maximum acceptable response time in milliseconds.
                         If None, uses value from Settings.TEST.PERFORMANCE_THRESHOLD_MS
            
        Returns:
            True if response time is within threshold
        """
        threshold = threshold_ms or Settings.TEST.PERFORMANCE_THRESHOLD_MS
        passed = self.response_time_ms <= threshold
        
        message = f"Response time {self.response_time_ms:.2f}ms <= {threshold}ms"
        api_logger.log_assertion("Response Time", passed, message)
        
        self.validations.append({
            'assertion': 'response_time',
            'passed': passed,
            'threshold_ms': threshold,
            'actual_ms': self.response_time_ms,
        })
        
        return passed
    
    def validate_schema(self, schema: Dict[str, Any]) -> bool:
        """
        Validate response JSON schema.
        
        Args:
            schema: JSON Schema to validate against
            
        Returns:
            True if response matches schema
        """
        try:
            response_body = self.response.json()
            validate(instance=response_body, schema=schema)
            
            api_logger.log_assertion("Schema Validation", True)
            self.validations.append({
                'assertion': 'schema_validation',
                'passed': True,
            })
            
            return True
        except ValidationError as e:
            api_logger.log_assertion("Schema Validation", False, str(e))
            
            self.validations.append({
                'assertion': 'schema_validation',
                'passed': False,
                'error': str(e),
            })
            
            return False
        except Exception as e:
            logger.error(f"Error validating schema: {str(e)}")
            return False
    
    def validate_required_fields(self, required_fields: List[str]) -> bool:
        """
        Validate that response contains all required fields.
        
        Args:
            required_fields: List of field names that must be present
            
        Returns:
            True if all required fields are present
        """
        try:
            response_body = self.response.json()
            missing_fields = []
            
            for field in required_fields:
                if not self._field_exists(response_body, field):
                    missing_fields.append(field)
            
            passed = len(missing_fields) == 0
            message = f"Missing fields: {missing_fields}" if missing_fields else "All required fields present"
            
            api_logger.log_assertion("Required Fields", passed, message)
            
            self.validations.append({
                'assertion': 'required_fields',
                'passed': passed,
                'required': required_fields,
                'missing': missing_fields,
            })
            
            return passed
        except Exception as e:
            logger.error(f"Error validating required fields: {str(e)}")
            return False
    
    def validate_field_value(self, field_path: str, expected_value: Any,
                            exact_match: bool = True) -> bool:
        """
        Validate specific field value in response.
        
        Args:
            field_path: Dot-notation path to field (e.g., 'user.name')
            expected_value: Expected field value
            exact_match: If True, uses equality comparison; if False, checks containment
            
        Returns:
            True if field value matches expectation
        """
        try:
            response_body = self.response.json()
            actual_value = self._get_field_value(response_body, field_path)
            
            if exact_match:
                passed = actual_value == expected_value
            else:
                passed = expected_value in str(actual_value)
            
            message = f"Field '{field_path}' value matches"
            api_logger.log_assertion(f"Field Value [{field_path}]", passed, message)
            
            self.validations.append({
                'assertion': f'field_value_{field_path}',
                'passed': passed,
                'field': field_path,
                'expected': expected_value,
                'actual': actual_value,
            })
            
            return passed
        except Exception as e:
            logger.error(f"Error validating field value: {str(e)}")
            return False
    
    def validate_field_type(self, field_path: str, expected_type: type) -> bool:
        """
        Validate field data type.
        
        Args:
            field_path: Dot-notation path to field
            expected_type: Expected Python type
            
        Returns:
            True if field type matches
        """
        try:
            response_body = self.response.json()
            actual_value = self._get_field_value(response_body, field_path)
            actual_type = type(actual_value)
            
            passed = actual_type == expected_type
            message = f"Field type is {actual_type.__name__}"
            
            api_logger.log_assertion(f"Field Type [{field_path}]", passed, message)
            
            self.validations.append({
                'assertion': f'field_type_{field_path}',
                'passed': passed,
                'field': field_path,
                'expected_type': expected_type.__name__,
                'actual_type': actual_type.__name__,
            })
            
            return passed
        except Exception as e:
            logger.error(f"Error validating field type: {str(e)}")
            return False
    
    def validate_response_type(self, expected_type: str = 'json') -> bool:
        """
        Validate response content type.
        
        Args:
            expected_type: Expected content type (json, xml, text, etc.)
            
        Returns:
            True if response type matches
        """
        content_type = self.response.headers.get('content-type', '').lower()
        passed = expected_type.lower() in content_type
        
        message = f"Content-type: {content_type}"
        api_logger.log_assertion("Response Type", passed, message)
        
        self.validations.append({
            'assertion': 'response_type',
            'passed': passed,
            'expected_type': expected_type,
            'actual_type': content_type,
        })
        
        return passed
    
    def validate_headers_present(self, required_headers: List[str]) -> bool:
        """
        Validate that response contains required headers.
        
        Args:
            required_headers: List of header names that must be present
            
        Returns:
            True if all required headers are present
        """
        response_headers = {k.lower(): v for k, v in self.response.headers.items()}
        missing_headers = [h for h in required_headers if h.lower() not in response_headers]
        
        passed = len(missing_headers) == 0
        message = f"Missing headers: {missing_headers}" if missing_headers else "All headers present"
        
        api_logger.log_assertion("Headers Present", passed, message)
        
        self.validations.append({
            'assertion': 'headers_present',
            'passed': passed,
            'required': required_headers,
            'missing': missing_headers,
        })
        
        return passed
    
    def get_response_body(self) -> Dict[str, Any]:
        """
        Get response body as JSON.
        
        Returns:
            Response body dictionary
        """
        try:
            return self.response.json()
        except:
            return {}
    
    def get_validations_summary(self) -> Dict[str, Any]:
        """
        Get summary of all validations performed.
        
        Returns:
            Dictionary with validation results
        """
        total = len(self.validations)
        passed = sum(1 for v in self.validations if v.get('passed', False))
        failed = total - passed
        
        return {
            'total_assertions': total,
            'passed': passed,
            'failed': failed,
            'success_rate': f"{(passed/total*100):.1f}%" if total > 0 else "N/A",
            'details': self.validations,
        }
    
    @staticmethod
    def _field_exists(obj: Any, field_path: str) -> bool:
        """
        Check if field exists in object using dot notation.
        
        Args:
            obj: Object to search
            field_path: Dot-notation path (e.g., 'user.profile.name')
            
        Returns:
            True if field exists
        """
        try:
            ResponseValidator._get_field_value(obj, field_path)
            return True
        except (KeyError, TypeError, AttributeError):
            return False
    
    @staticmethod
    def _get_field_value(obj: Any, field_path: str) -> Any:
        """
        Get field value from object using dot notation.
        
        Args:
            obj: Object to search
            field_path: Dot-notation path (e.g., 'user.profile.name')
            
        Returns:
            Field value
            
        Raises:
            KeyError: If field not found
        """
        fields = field_path.split('.')
        current = obj
        
        for field in fields:
            if isinstance(current, dict):
                current = current[field]
            elif isinstance(current, list):
                # Handle array indexing (e.g., 'items.0.name')
                current = current[int(field)]
            else:
                current = getattr(current, field)
        
        return current


class SchemaValidator:
    """
    Validator for JSON schemas.
    
    Provides utilities for validating JSON Schema compliance.
    """
    
    @staticmethod
    def validate_against_schema(data: Dict[str, Any], schema: Dict[str, Any]) -> bool:
        """
        Validate data against JSON schema.
        
        Args:
            data: Data to validate
            schema: JSON schema
            
        Returns:
            True if data is valid according to schema
        """
        try:
            validate(instance=data, schema=schema)
            return True
        except ValidationError as e:
            logger.error(f"Schema validation failed: {str(e)}")
            return False
    
    @staticmethod
    def get_schema_violations(data: Dict[str, Any], schema: Dict[str, Any]) -> List[str]:
        """
        Get list of schema violations.
        
        Args:
            data: Data to validate
            schema: JSON schema
            
        Returns:
            List of violation messages
        """
        violations = []
        validator = Draft7Validator(schema)
        
        for error in validator.iter_errors(data):
            path = '.'.join(str(p) for p in error.path) or 'root'
            violations.append(f"Field '{path}': {error.message}")
        
        return violations
