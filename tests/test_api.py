"""
API endpoint tests
"""

import pytest
from fastapi.testclient import TestClient
from main import app
from datetime import datetime

client = TestClient(app)


class TestHealthEndpoint:
    """Test health check endpoint"""
    
    def test_health_check(self):
        """Test health check returns 200"""
        response = client.get("/health")
        assert response.status_code == 200
        assert response.json()["status"] == "healthy"


class TestRootEndpoint:
    """Test root endpoint"""
    
    def test_root_endpoint(self):
        """Test root endpoint returns API info"""
        response = client.get("/")
        assert response.status_code == 200
        data = response.json()
        assert "message" in data
        assert "version" in data


class TestAnalysisEndpoints:
    """Test analysis endpoints"""
    
    def test_list_analyses_empty(self):
        """Test listing analyses when empty"""
        response = client.get("/api/v1/list")
        assert response.status_code == 200
        data = response.json()
        assert "analyses" in data
        assert isinstance(data["analyses"], list)
    
    def test_upload_without_files(self):
        """Test upload endpoint without files"""
        response = client.post("/api/v1/upload")
        assert response.status_code == 422  # Validation error
    
    def test_get_nonexistent_results(self):
        """Test getting results for non-existent analysis"""
        response = client.get("/api/v1/results/nonexistent")
        assert response.status_code == 404
    
    def test_delete_nonexistent_analysis(self):
        """Test deleting non-existent analysis"""
        response = client.delete("/api/v1/nonexistent")
        assert response.status_code == 404


if __name__ == "__main__":
    pytest.main([__file__, "-v", "--tb=short"])
