"""
Validation tests to verify the testing infrastructure is working correctly.
"""

import pytest
from pathlib import Path
import tempfile
from unittest.mock import Mock, patch


class TestTestingInfrastructure:
    """Test suite to validate the testing infrastructure setup."""
    
    def test_pytest_is_working(self):
        """Verify that pytest is functioning correctly."""
        assert True
        assert 1 + 1 == 2
        assert "hello" == "hello"
    
    def test_fixtures_are_available(self, temp_dir, mock_config, sample_data):
        """Verify that shared fixtures are available and working."""
        # Test temp_dir fixture
        assert temp_dir.exists()
        assert temp_dir.is_dir()
        
        # Test mock_config fixture
        assert isinstance(mock_config, dict)
        assert "database_url" in mock_config
        
        # Test sample_data fixture
        assert isinstance(sample_data, dict)
        assert "users" in sample_data
        assert len(sample_data["users"]) == 2
    
    def test_temp_dir_fixture_creates_clean_directory(self, temp_dir):
        """Verify temp_dir fixture creates a clean temporary directory."""
        # Directory should be empty initially
        assert list(temp_dir.iterdir()) == []
        
        # Should be able to create files in it
        test_file = temp_dir / "test.txt"
        test_file.write_text("test content")
        assert test_file.exists()
        assert test_file.read_text() == "test content"
    
    def test_mock_functionality(self, mock_http_client, mock_database):
        """Verify that mocking functionality is working."""
        # Test mock HTTP client
        response = mock_http_client.get("/test")
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
        
        # Test mock database
        result = mock_database.fetchone()
        assert result["id"] == 1
        assert result["name"] == "test"
    
    def test_environment_variables_mock(self, mock_env_vars):
        """Verify environment variable mocking works."""
        import os
        assert os.environ.get("ENVIRONMENT") == "test"
        assert os.environ.get("DEBUG") == "true"
    
    def test_sample_text_file_fixture(self, sample_text_file):
        """Verify sample text file fixture works correctly."""
        assert sample_text_file.exists()
        assert sample_text_file.is_file()
        
        content = sample_text_file.read_text()
        assert "sample text file" in content
        assert len(content.splitlines()) >= 3
    
    def test_rag_components_mock(self, mock_rag_components):
        """Verify RAG components mocking works."""
        retriever = mock_rag_components["retriever"]
        generator = mock_rag_components["generator"]
        
        # Test retriever
        results = retriever.retrieve("test query")
        assert len(results) == 2
        assert results[0]["id"] == "doc1"
        assert results[0]["score"] == 0.95
        
        # Test generator
        response = generator.generate("test input")
        assert "Generated response" in response
    
    def test_vector_store_mock(self, mock_vector_store):
        """Verify vector store mocking works."""
        # Test adding documents
        result = mock_vector_store.add_documents(["doc1", "doc2"])
        assert result is True
        
        # Test similarity search
        similar_docs = mock_vector_store.similarity_search("query")
        assert len(similar_docs) == 2
        assert "Similar document 1" in similar_docs[0]["content"]


@pytest.mark.unit
class TestUnitTestMarker:
    """Test the unit test marker."""
    
    def test_unit_marker_works(self):
        """This test should be marked as a unit test."""
        assert True


@pytest.mark.integration
class TestIntegrationTestMarker:
    """Test the integration test marker."""
    
    def test_integration_marker_works(self):
        """This test should be marked as an integration test."""
        assert True


@pytest.mark.slow
class TestSlowTestMarker:
    """Test the slow test marker."""
    
    def test_slow_marker_works(self):
        """This test should be marked as slow."""
        assert True


class TestParametrizedTests:
    """Test parametrized testing functionality."""
    
    @pytest.mark.parametrize("input_value,expected", [
        (1, 2),
        (2, 4),
        (3, 6),
        (0, 0),
    ])
    def test_parametrized_doubling(self, input_value, expected):
        """Test parametrized tests work correctly."""
        result = input_value * 2
        assert result == expected
    
    @pytest.mark.parametrize("text,expected_length", [
        ("hello", 5),
        ("world", 5),
        ("", 0),
        ("test", 4),
    ])
    def test_parametrized_string_length(self, text, expected_length):
        """Test string length with parametrized inputs."""
        assert len(text) == expected_length


class TestErrorHandling:
    """Test error handling and exception testing."""
    
    def test_exception_handling(self):
        """Test that we can test exceptions properly."""
        with pytest.raises(ValueError):
            int("not_a_number")
        
        with pytest.raises(ZeroDivisionError):
            1 / 0
        
        with pytest.raises(KeyError):
            {}["missing_key"]


class TestMockingAndPatching:
    """Test advanced mocking and patching functionality."""
    
    @patch('builtins.open')
    def test_file_operations_mocking(self, mock_open):
        """Test file operations can be mocked."""
        mock_open.return_value.__enter__.return_value.read.return_value = "mocked content"
        
        with open("fake_file.txt", "r") as f:
            content = f.read()
        
        assert content == "mocked content"
        mock_open.assert_called_once_with("fake_file.txt", "r")
    
    def test_mock_object_creation(self):
        """Test creating mock objects directly."""
        mock_obj = Mock()
        mock_obj.method.return_value = "test_value"
        
        result = mock_obj.method("arg1", "arg2")
        assert result == "test_value"
        mock_obj.method.assert_called_once_with("arg1", "arg2")