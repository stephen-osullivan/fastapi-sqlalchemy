"""Tests for user API endpoints"""


class TestRootEndpoints:
    """Test root and health check endpoints"""
    
    def test_read_root(self, client):
        """Test root endpoint"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert data["docs"] == "/docs"
    
    def test_health_check(self, client):
        """Test health check endpoint"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json() == {"status": "healthy"}


class TestCreateUser:
    """Test user creation endpoint"""
    
    def test_create_user_success(self, client, sample_user):
        """Test creating a new user successfully"""
        response = client.post("/users/", json=sample_user)
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == sample_user["name"]
        assert data["email"] == sample_user["email"]
        assert data["role"] == sample_user["role"]
        assert "id" in data
    
    def test_create_user_duplicate_email(self, client, sample_user):
        """Test creating user with duplicate email fails"""
        # Create first user
        client.post("/users/", json=sample_user)
        
        # Try to create another user with same email
        response = client.post("/users/", json=sample_user)
        assert response.status_code == 409
        assert "already exists" in response.json()["detail"].lower()
    
    def test_create_user_missing_fields(self, client):
        """Test creating user with missing required fields"""
        incomplete_user = {"name": "Test User"}
        response = client.post("/users/", json=incomplete_user)
        assert response.status_code == 422


class TestReadUsers:
    """Test user retrieval endpoints"""
    
    def test_get_user_by_id(self, client, sample_user):
        """Test getting a user by ID"""
        # Create a user first
        create_response = client.post("/users/", json=sample_user)
        user_id = create_response.json()["id"]
        
        # Get the user
        response = client.get(f"/users/{user_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        assert data["email"] == sample_user["email"]
    
    def test_get_user_not_found(self, client):
        """Test getting a non-existent user"""
        response = client.get("/users/999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()
    
    def test_get_all_users_empty(self, client):
        """Test getting all users when database is empty"""
        response = client.get("/users/")
        assert response.status_code == 200
        assert response.json() == []
    
    def test_get_all_users(self, client, sample_user, sample_user_2):
        """Test getting all users"""
        # Create multiple users
        client.post("/users/", json=sample_user)
        client.post("/users/", json=sample_user_2)
        
        # Get all users
        response = client.get("/users/")
        assert response.status_code == 200
        data = response.json()
        assert len(data) == 2
        
        emails = [user["email"] for user in data]
        assert sample_user["email"] in emails
        assert sample_user_2["email"] in emails
    
    def test_get_users_with_pagination(self, client):
        """Test pagination parameters"""
        # Create multiple users
        for i in range(5):
            user = {
                "name": f"User {i}",
                "email": f"user{i}@example.com",
                "role": "user"
            }
            client.post("/users/", json=user)
        
        # Test with limit
        response = client.get("/users/?limit=3")
        assert response.status_code == 200
        assert len(response.json()) == 3
        
        # Test with skip
        response = client.get("/users/?skip=2&limit=2")
        assert response.status_code == 200
        assert len(response.json()) == 2


class TestUpdateUser:
    """Test user update endpoint"""
    
    def test_update_user_partial(self, client, sample_user):
        """Test partial update of user (PATCH)"""
        # Create a user
        create_response = client.post("/users/", json=sample_user)
        user_id = create_response.json()["id"]
        
        # Update only the name
        update_data = {"name": "John Updated"}
        response = client.patch(f"/users/{user_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "John Updated"
        assert data["email"] == sample_user["email"]  # Email unchanged
        assert data["role"] == sample_user["role"]    # Role unchanged
    
    def test_update_user_multiple_fields(self, client, sample_user):
        """Test updating multiple fields"""
        # Create a user
        create_response = client.post("/users/", json=sample_user)
        user_id = create_response.json()["id"]
        
        # Update name and role
        update_data = {"name": "John Updated", "role": "senior developer"}
        response = client.patch(f"/users/{user_id}", json=update_data)
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "John Updated"
        assert data["role"] == "senior developer"
        assert data["email"] == sample_user["email"]
    
    def test_update_user_not_found(self, client):
        """Test updating a non-existent user"""
        update_data = {"name": "Test"}
        response = client.patch("/users/999", json=update_data)
        assert response.status_code == 404
    
    def test_update_user_empty_payload(self, client, sample_user):
        """Test updating with empty payload (no fields to update)"""
        # Create a user
        create_response = client.post("/users/", json=sample_user)
        user_id = create_response.json()["id"]
        
        # Update with empty payload
        response = client.patch(f"/users/{user_id}", json={})
        assert response.status_code == 200
        data = response.json()
        # All fields should remain unchanged
        assert data["name"] == sample_user["name"]
        assert data["email"] == sample_user["email"]
        assert data["role"] == sample_user["role"]


class TestDeleteUser:
    """Test user deletion endpoint"""
    
    def test_delete_user_success(self, client, sample_user):
        """Test deleting a user successfully"""
        # Create a user
        create_response = client.post("/users/", json=sample_user)
        user_id = create_response.json()["id"]
        
        # Delete the user
        response = client.delete(f"/users/{user_id}")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        
        # Verify user is deleted
        get_response = client.get(f"/users/{user_id}")
        assert get_response.status_code == 404
    
    def test_delete_user_not_found(self, client):
        """Test deleting a non-existent user"""
        response = client.delete("/users/999")
        assert response.status_code == 404
        assert "not found" in response.json()["detail"].lower()


class TestUserWorkflow:
    """Test complete user workflow"""
    
    def test_full_crud_workflow(self, client, sample_user):
        """Test complete CRUD workflow"""
        # 1. Create a user
        create_response = client.post("/users/", json=sample_user)
        assert create_response.status_code == 201
        user_id = create_response.json()["id"]
        
        # 2. Read the user
        get_response = client.get(f"/users/{user_id}")
        assert get_response.status_code == 200
        assert get_response.json()["email"] == sample_user["email"]
        
        # 3. Update the user
        update_response = client.patch(
            f"/users/{user_id}",
            json={"role": "senior developer"}
        )
        assert update_response.status_code == 200
        assert update_response.json()["role"] == "senior developer"
        
        # 4. List all users
        list_response = client.get("/users/")
        assert list_response.status_code == 200
        assert len(list_response.json()) == 1
        
        # 5. Delete the user
        delete_response = client.delete(f"/users/{user_id}")
        assert delete_response.status_code == 200
        
        # 6. Verify deletion
        verify_response = client.get(f"/users/{user_id}")
        assert verify_response.status_code == 404

