"""
Logging utility for API Testing Framework.

Provides:
- Centralized logging configuration
- Color-coded console output
- File logging
- Request/Response logging
"""

import logging
import logging.handlers
from typing import Optional
import colorlog

from config.settings import Settings


class LoggerFactory:
    """Factory for creating and configuring loggers."""
    
    _loggers = {}
    _initialized = False
    
    @classmethod
    def get_logger(cls, name: str) -> logging.Logger:
        """
        Get or create a logger instance.
        
        Args:
            name: Logger name (typically __name__)
            
        Returns:
            Configured logger instance
        """
        if name not in cls._loggers:
            logger = logging.getLogger(name)
            
            if not cls._initialized:
                cls._configure_logging()
            
            cls._loggers[name] = logger
        
        return cls._loggers[name]
    
    @classmethod
    def _configure_logging(cls) -> None:
        """Configure logging system."""
        log_level = getattr(logging, Settings.LOGGING.LOG_LEVEL, logging.INFO)
        
        # Create root logger
        root_logger = logging.getLogger()
        root_logger.setLevel(log_level)
        
        # Remove existing handlers
        for handler in root_logger.handlers[:]:
            root_logger.removeHandler(handler)
        
        # Console Handler with color
        console_handler = cls._create_console_handler(log_level)
        root_logger.addHandler(console_handler)
        
        # File Handler
        file_handler = cls._create_file_handler(log_level)
        root_logger.addHandler(file_handler)
        
        cls._initialized = True
    
    @staticmethod
    def _create_console_handler(log_level: int) -> logging.Handler:
        """Create and configure console handler with colors."""
        handler = colorlog.StreamHandler()
        handler.setLevel(log_level)
        
        formatter = colorlog.ColoredFormatter(
            '%(log_color)s%(asctime)s - %(name)s - %(levelname)s - '
            '[%(filename)s:%(lineno)d]%(reset)s - %(message)s',
            datefmt=Settings.LOGGING.DATE_FORMAT,
            log_colors={
                'DEBUG': 'cyan',
                'INFO': 'green',
                'WARNING': 'yellow',
                'ERROR': 'red',
                'CRITICAL': 'red,bg_white',
            }
        )
        handler.setFormatter(formatter)
        return handler
    
    @staticmethod
    def _create_file_handler(log_level: int) -> logging.Handler:
        """Create and configure file handler."""
        log_file = Settings.LOGGING.LOG_FILE_PATH
        
        handler = logging.handlers.RotatingFileHandler(
            log_file,
            maxBytes=10_485_760,  # 10MB
            backupCount=5
        )
        handler.setLevel(log_level)
        
        formatter = logging.Formatter(Settings.LOGGING.LOG_FORMAT)
        handler.setFormatter(formatter)
        
        return handler


class APILogger:
    """Specialized logger for API requests and responses."""
    
    def __init__(self, name: str = __name__):
        """Initialize API logger."""
        self.logger = LoggerFactory.get_logger(name)
    
    def log_request(self, method: str, url: str, headers: Optional[dict] = None,
                   params: Optional[dict] = None, data: Optional[dict] = None) -> None:
        """
        Log API request details.
        
        Args:
            method: HTTP method
            url: Request URL
            headers: Request headers
            params: Query parameters
            data: Request body
        """
        self.logger.info(f"➤ Request: {method} {url}")
        
        if headers:
            self.logger.debug(f"Headers: {self._mask_sensitive(headers)}")
        
        if params:
            self.logger.debug(f"Params: {params}")
        
        if data:
            self.logger.debug(f"Body: {self._mask_sensitive(data)}")
    
    def log_response(self, status_code: int, response_time: float,
                    response_data: Optional[dict] = None) -> None:
        """
        Log API response details.
        
        Args:
            status_code: HTTP status code
            response_time: Response time in milliseconds
            response_data: Response body
        """
        status_emoji = "✓" if 200 <= status_code < 300 else "✗"
        self.logger.info(f"{status_emoji} Response: {status_code} ({response_time:.2f}ms)")
        
        if response_data and Settings.TEST.DEBUG_MODE:
            self.logger.debug(f"Response Body: {response_data}")
    
    def log_assertion(self, assertion_name: str, passed: bool,
                     message: Optional[str] = None) -> None:
        """
        Log assertion result.
        
        Args:
            assertion_name: Name of the assertion
            passed: Whether assertion passed
            message: Optional message
        """
        status = "PASSED" if passed else "FAILED"
        emoji = "✓" if passed else "✗"
        
        log_message = f"{emoji} Assertion [{assertion_name}]: {status}"
        if message:
            log_message += f" - {message}"
        
        if passed:
            self.logger.info(log_message)
        else:
            self.logger.error(log_message)
    
    @staticmethod
    def _mask_sensitive(data: dict) -> dict:
        """
        Mask sensitive information in headers/data.
        
        Args:
            data: Dictionary to mask
            
        Returns:
            Dictionary with sensitive values masked
        """
        sensitive_keys = {
            'password', 'token', 'api_key', 'secret', 'authorization',
            'x-api-key', 'x-auth-token', 'access_token', 'refresh_token'
        }
        
        masked = {}
        for key, value in data.items():
            if key.lower() in sensitive_keys:
                masked[key] = '***MASKED***'
            else:
                masked[key] = value
        
        return masked


# Create module-level logger instance
logger = LoggerFactory.get_logger(__name__)
api_logger = APILogger(__name__)
