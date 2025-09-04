"""
Shared pytest fixtures for the entire test suite.
"""

import pytest
import tempfile
import shutil
from pathlib import Path
from unittest.mock import Mock, patch
import os
from typing import Dict, Any, Generator


@pytest.fixture
def temp_dir() -> Generator[Path, None, None]:
    """Create a temporary directory for testing."""
    with tempfile.TemporaryDirectory() as temp_dir:
        yield Path(temp_dir)


@pytest.fixture
def mock_config() -> Dict[str, Any]:
    """Provide a mock configuration for testing."""
    return {
        "database_url": "sqlite:///test.db",
        "api_key": "test-key-123",
        "debug": True,
        "host": "localhost",
        "port": 8000,
        "log_level": "DEBUG"
    }


@pytest.fixture
def mock_env_vars() -> Generator[None, None, None]:
    """Mock environment variables for testing."""
    test_env = {
        "ENVIRONMENT": "test",
        "DATABASE_URL": "sqlite:///test.db",
        "API_KEY": "test-key-123",
        "DEBUG": "true"
    }
    
    with patch.dict(os.environ, test_env, clear=False):
        yield


@pytest.fixture
def sample_text_file(temp_dir: Path) -> Path:
    """Create a sample text file for testing."""
    file_path = temp_dir / "sample.txt"
    content = """This is a sample text file for testing purposes.
It contains multiple lines of text.
This can be used to test file processing functionality."""
    
    file_path.write_text(content, encoding="utf-8")
    return file_path


@pytest.fixture
def mock_http_client():
    """Mock HTTP client for API testing."""
    mock_client = Mock()
    mock_client.get.return_value.status_code = 200
    mock_client.get.return_value.json.return_value = {"status": "ok"}
    mock_client.post.return_value.status_code = 201
    mock_client.post.return_value.json.return_value = {"id": 1, "created": True}
    return mock_client


@pytest.fixture
def mock_database():
    """Mock database connection for testing."""
    mock_db = Mock()
    mock_db.execute.return_value = Mock()
    mock_db.fetchone.return_value = {"id": 1, "name": "test"}
    mock_db.fetchall.return_value = [{"id": 1, "name": "test1"}, {"id": 2, "name": "test2"}]
    return mock_db


@pytest.fixture
def mock_logger():
    """Mock logger for testing."""
    mock_log = Mock()
    return mock_log


@pytest.fixture(autouse=True)
def reset_caches():
    """Reset any global caches before each test."""
    yield


@pytest.fixture
def sample_data():
    """Provide sample data for testing."""
    return {
        "users": [
            {"id": 1, "name": "Alice", "email": "alice@example.com"},
            {"id": 2, "name": "Bob", "email": "bob@example.com"},
        ],
        "posts": [
            {"id": 1, "title": "Test Post", "content": "This is a test post", "user_id": 1},
            {"id": 2, "title": "Another Post", "content": "Another test post", "user_id": 2},
        ]
    }


@pytest.fixture
def mock_rag_components():
    """Mock RAG (Retrieval Augmented Generation) components for testing."""
    mock_retriever = Mock()
    mock_retriever.retrieve.return_value = [
        {"id": "doc1", "content": "Sample document 1", "score": 0.95},
        {"id": "doc2", "content": "Sample document 2", "score": 0.87}
    ]
    
    mock_generator = Mock()
    mock_generator.generate.return_value = "Generated response based on retrieved documents"
    
    return {
        "retriever": mock_retriever,
        "generator": mock_generator
    }


@pytest.fixture
def mock_vector_store():
    """Mock vector store for testing."""
    mock_store = Mock()
    mock_store.add_documents.return_value = True
    mock_store.similarity_search.return_value = [
        {"content": "Similar document 1", "metadata": {"source": "test1.txt"}},
        {"content": "Similar document 2", "metadata": {"source": "test2.txt"}}
    ]
    return mock_store