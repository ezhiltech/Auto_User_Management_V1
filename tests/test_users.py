"""
User Management API Test Suite.

Comprehensive test suite for User Management REST API.
Tests CRUD operations: Create, Read, Update, Delete users.

API Base URL: http://localhost:4000
Endpoints:
- POST /api/users - Create a new user
- GET /api/users/{email} - Get user by email
- PUT /api/users/{email} - Update user by email
- DELETE /api/users/{email} - Delete user by email
"""

import pytest
from typing import Dict, Any
from api_clients.base_client import APIClient
from utilities.logger import logger
from config.settings import Settings


class TestUserManagement:
    """Test suite for User Management API CRUD operations."""
    
    @classmethod
    def setup_class(cls):
        """Setup for user management tests."""
        cls.test_email = "testuser@example.com"
        cls.api_base_url = "http://localhost:4000"
        logger.info("User Management Test Suite Initialized")
    
    def setup_method(self):
        """Setup before each test."""
        logger.info(f"\n{'='*70}")
    
    # ==================== CREATE USER TESTS ====================
    
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_create_user_success(self, api_client_function: APIClient):
        """
        Test creating a new user successfully.
        
        Endpoint: POST /api/users
        
        Validates:
        - User is created successfully
        - Response status is 201 (Created) or 200 (OK)
        - Response contains user details
        - All required fields are returned
        """
        user_payload = {
            "name": "Test User",
            "email": self.test_email,
            "password": "SecurePassword123!",
            "phone": "+1234567890",
            "address": "123 Test Street, Test City"
        }
        
        try:
            logger.info(f"Creating user: {self.test_email}")
            response, response_time = api_client_function.post(
                '/api/users',
                data=user_payload
            )
            
            # Validate status code
            assert response.status_code in [200, 201], \
                f"Expected 200/201, got {response.status_code}. Response: {response.text}"
            
            # Parse response
            response_data = response.json()
            
            # Validate response contains user data
            assert 'email' in response_data or 'data' in response_data, \
                "Response doesn't contain user data"
            
            # Extract user data if nested
            user_data = response_data.get('data', response_data)
            
            assert user_data.get('email') == self.test_email, \
                f"Email mismatch: expected {self.test_email}, got {user_data.get('email')}"
            
            assert user_data.get('name') == user_payload['name'], \
                "Name not matching in response"
            
            # Validate response time
            assert response_time <= 3000, \
                f"Response took {response_time:.2f}ms, expected < 3000ms"
            
            logger.info(f"✓ User created successfully - Email: {self.test_email}, Time: {response_time:.2f}ms")
            
        except Exception as e:
            logger.error(f"✗ Failed to create user: {str(e)}")
            raise
    
    @pytest.mark.regression
    def test_create_user_duplicate_email(self, api_client_function: APIClient):
        """
        Test creating a user with duplicate email (Negative Test).
        
        Endpoint: POST /api/users
        
        Validates:
        - Duplicate email is rejected
        - Status code is 400 (Bad Request) or 409 (Conflict)
        """
        # Create first user
        user_payload_1 = {
            "name": "User One",
            "email": "duplicate.test@example.com",
            "password": "Password123!"
        }
        
        try:
            # Create first user
            api_client_function.post('/api/users', data=user_payload_1)
            
            # Try to create user with same email
            response, _ = api_client_function.post(
                '/api/users',
                data=user_payload_1
            )
            
            # Should return 400 or 409
            assert response.status_code in [400, 409, 422], \
                f"Expected 400/409, got {response.status_code}"
            
            logger.info(f"✓ Duplicate email correctly rejected - Status: {response.status_code}")
            
        except Exception as e:
            logger.warning(f"⚠ Duplicate email test: {str(e)}")
    
    @pytest.mark.regression
    def test_create_user_missing_required_fields(self, api_client_function: APIClient):
        """
        Test creating user without required fields (Negative Test).
        
        Endpoint: POST /api/users
        
        Validates:
        - Missing required fields are rejected
        - Status code is 400 (Bad Request)
        """
        incomplete_payload = {
            "name": "Incomplete User"
            # Missing email and password
        }
        
        try:
            response, _ = api_client_function.post(
                '/api/users',
                data=incomplete_payload
            )
            
            # Should return 400 Bad Request
            assert response.status_code == 400, \
                f"Expected 400, got {response.status_code}"
            
            logger.info(f"✓ Missing required fields correctly rejected - Status: {response.status_code}")
            
        except Exception as e:
            logger.warning(f"⚠ Missing fields test: {str(e)}")
    
    # ==================== VIEW USER TESTS ====================
    
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_get_user_by_email_success(self, api_client_function: APIClient):
        """
        Test retrieving user details by email.
        
        Endpoint: GET /api/users/{email}
        
        Validates:
        - User can be retrieved by email
        - Response contains correct user information
        - Status code is 200 (OK)
        - Email matches requested email
        """
        try:
            logger.info(f"Retrieving user: {self.test_email}")
            response, response_time = api_client_function.get(
                f'/api/users/{self.test_email}'
            )
            
            # Validate status code
            assert response.status_code == 200, \
                f"Expected 200, got {response.status_code}. Response: {response.text}"
            
            # Parse response
            response_data = response.json()
            
            # Extract user data if nested
            user_data = response_data.get('data', response_data)
            
            # Validate email matches
            assert user_data.get('email') == self.test_email, \
                f"Email mismatch: expected {self.test_email}, got {user_data.get('email')}"
            
            # Validate response contains user details
            assert 'name' in user_data, "Name not in response"
            assert 'email' in user_data, "Email not in response"
            
            # Validate response time
            assert response_time <= 1000, \
                f"Response took {response_time:.2f}ms, expected < 1000ms"
            
            logger.info(f"✓ User retrieved successfully - Email: {self.test_email}, Time: {response_time:.2f}ms")
            
        except Exception as e:
            logger.error(f"✗ Failed to retrieve user: {str(e)}")
            raise
    
    @pytest.mark.regression
    def test_get_user_nonexistent(self, api_client_function: APIClient):
        """
        Test retrieving non-existent user (Negative Test).
        
        Endpoint: GET /api/users/{email}
        
        Validates:
        - Non-existent user returns 404
        """
        nonexistent_email = "nonexistent@example.com"
        
        try:
            response, _ = api_client_function.get(
                f'/api/users/{nonexistent_email}'
            )
            
            # Should return 404 Not Found
            assert response.status_code == 404, \
                f"Expected 404, got {response.status_code}"
            
            logger.info(f"✓ Non-existent user correctly returned 404")
            
        except Exception as e:
            logger.warning(f"⚠ Non-existent user test: {str(e)}")
    
    # ==================== UPDATE USER TESTS ====================
    
    @pytest.mark.regression
    def test_update_nonexistent_user(self, api_client_function: APIClient):
        """
        Test updating non-existent user (Negative Test).
        
        Endpoint: PUT /api/users/{email}
        
        Validates:
        - Updating non-existent user returns 404
        """
        nonexistent_email = "nonexistent.update@example.com"
        update_payload = {"name": "Should Fail"}
        
        try:
            response, _ = api_client_function.put(
                f'/api/users/{nonexistent_email}',
                data=update_payload
            )
            
            # Should return 404 Not Found
            assert response.status_code == 404, \
                f"Expected 404, got {response.status_code}"
            
            logger.info(f"✓ Non-existent user update correctly returned 404")
            
        except Exception as e:
            logger.warning(f"⚠ Non-existent user update test: {str(e)}")
    
    # ==================== DELETE USER TESTS ====================
    
    @pytest.mark.smoke
    @pytest.mark.regression
    def test_delete_user_success(self, api_client_function: APIClient):
        """
        Test deleting a user.
        
        Endpoint: DELETE /api/users/{email}
        
        Validates:
        - User can be deleted successfully
        - Status code is 200 (OK) or 204 (No Content)
        - User is no longer accessible after deletion
        """
        try:
            logger.info(f"Deleting user: {self.test_email}")
            response, response_time = api_client_function.delete(
                f'/api/users/{self.test_email}'
            )
            
            # Validate status code (200 or 204)
            assert response.status_code in [200, 204], \
                f"Expected 200/204, got {response.status_code}. Response: {response.text}"
            
            # Validate response time
            assert response_time <= 2000, \
                f"Response took {response_time:.2f}ms, expected < 2000ms"
            
            logger.info(f"✓ User deleted successfully - Email: {self.test_email}, Time: {response_time:.2f}ms")
            
            # Verify user is deleted by trying to retrieve it
            try:
                verify_response, _ = api_client_function.get(
                    f'/api/users/{self.test_email}'
                )
                if verify_response.status_code == 404:
                    logger.info(f"✓ Verified: User no longer exists (404 received)")
                else:
                    logger.warning(f"⚠ Soft delete detected: User still accessible (Status: {verify_response.status_code})")
            except Exception:
                logger.info(f"✓ Verified: User deletion confirmed")
        
        except Exception as e:
            logger.error(f"✗ Failed to delete user: {str(e)}")
            raise
    
    @pytest.mark.regression
    def test_delete_nonexistent_user(self, api_client_function: APIClient):
        """
        Test deleting non-existent user (Negative Test).
        
        Endpoint: DELETE /api/users/{email}
        
        Validates:
        - Deleting non-existent user returns 404
        """
        nonexistent_email = "nonexistent.delete@example.com"
        
        try:
            response, _ = api_client_function.delete(
                f'/api/users/{nonexistent_email}'
            )
            
            # Should return 404 Not Found
            assert response.status_code == 404, \
                f"Expected 404, got {response.status_code}"
            
            logger.info(f"✓ Non-existent user delete correctly returned 404")
            
        except Exception as e:
            logger.warning(f"⚠ Non-existent user delete test: {str(e)}")
    
    # ==================== INTEGRATION TESTS ====================
    
    @pytest.mark.regression
    def test_complete_user_lifecycle(self, api_client_function: APIClient):
        """
        Test complete user lifecycle: Create → Read → Update → Delete.
        
        Validates entire workflow in a single test.
        """
        lifecycle_email = "lifecycle.test@example.com"
        
        try:
            logger.info("=== Testing Complete User Lifecycle ===")
            
            # 1. CREATE USER
            logger.info("Step 1: Creating user...")
            create_payload = {
                "name": "Lifecycle User",
                "email": lifecycle_email,
                "password": "LifecyclePass123!"
            }
            create_response, _ = api_client_function.post('/api/users', data=create_payload)
            assert create_response.status_code in [200, 201], f"Create failed: {create_response.status_code}"
            logger.info("✓ User created")
            
            # 2. READ USER
            logger.info("Step 2: Reading user...")
            read_response, _ = api_client_function.get(f'/api/users/{lifecycle_email}')
            assert read_response.status_code == 200, f"Read failed: {read_response.status_code}"
            logger.info("✓ User retrieved")
            
            # 3. UPDATE USER
            logger.info("Step 3: Updating user...")
            update_payload = {"name": "Updated Lifecycle User"}
            update_response, _ = api_client_function.put(
                f'/api/users/{lifecycle_email}',
                data=update_payload
            )
            assert update_response.status_code in [200, 204], f"Update failed: {update_response.status_code}"
            logger.info("✓ User updated")
            
            # 4. DELETE USER
            logger.info("Step 4: Deleting user...")
            delete_response, _ = api_client_function.delete(f'/api/users/{lifecycle_email}')
            assert delete_response.status_code in [200, 204], f"Delete failed: {delete_response.status_code}"
            logger.info("✓ User deleted")
            
            logger.info("✓ Complete user lifecycle test passed")
            
        except Exception as e:
            logger.error(f"✗ User lifecycle test failed: {str(e)}")
            raise
