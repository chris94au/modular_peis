import pytest
from datetime import datetime, timezone
from uuid import uuid4
from pydantic import ValidationError

from peis_core.models import Document
from peis_core.exceptions import ResourceNotFoundError

from storage_engine import SQLiteStorageProvider, Base


@pytest.fixture
def storage_provider():
    """Stellt eine frische In-Memory-Datenbank mit StaticPool für jeden Test bereit."""
    provider = SQLiteStorageProvider(connection_string="sqlite:///:memory:", use_static_pool=True)
    Base.metadata.create_all(bind=provider.engine)
    return provider


def get_now():
    return datetime.now(timezone.utc)


def test_save_and_load_document(storage_provider):
    doc_id = uuid4()
    now = get_now()
    doc = Document(
        id=doc_id,
        created_at=now,
        updated_at=now,
        title="Test Document",
        content="This is test content.",
        language="de",
        metadata={"category": "test"}
    )

    storage_provider.save(doc)
    loaded = storage_provider.load(doc_id)

    assert loaded.id == doc_id
    assert loaded.title == "Test Document"
    assert loaded.content == "This is test content."
    assert loaded.language == "de"
    assert loaded.metadata["category"] == "test"


def test_update_document(storage_provider):
    doc_id = uuid4()
    now = get_now()
    doc = Document(
        id=doc_id,
        created_at=now,
        updated_at=now,
        title="Initial Title",
        content="Initial Content",
        language="en"
    )

    storage_provider.save(doc)

    updated_now = get_now()
    updated_doc = Document(
        id=doc_id,
        created_at=now,
        updated_at=updated_now,
        title="Updated Title",
        content="Updated Content",
        language="en"
    )
    storage_provider.save(updated_doc)

    loaded = storage_provider.load(doc_id)
    assert loaded.title == "Updated Title"
    assert loaded.content == "Updated Content"


def test_delete_document(storage_provider):
    doc_id = uuid4()
    now = get_now()
    doc = Document(
        id=doc_id,
        created_at=now,
        updated_at=now,
        title="To be deleted",
        content="Delete me",
        language="en"
    )

    storage_provider.save(doc)
    assert storage_provider.load(doc_id) is not None

    storage_provider.delete(doc_id)

    with pytest.raises(ResourceNotFoundError):
        storage_provider.load(doc_id)


def test_delete_non_existent_raises_error(storage_provider):
    with pytest.raises(ResourceNotFoundError):
        storage_provider.delete(uuid4())


def test_validation_invalid_entity():
    now = get_now()
    with pytest.raises(ValidationError):
        Document(
            id=uuid4(),
            created_at=now,
            updated_at=now,
            title="",
            content="Content",
            language="de"
        )


def test_search_documents(storage_provider):
    now = get_now()
    doc1 = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Clean Architecture Guide",
        content="Learn about ports and adapters.",
        language="en"
    )
    doc2 = Document(
        id=uuid4(),
        created_at=now,
        updated_at=now,
        title="Database Design",
        content="SQLAlchemy and SQLite.",
        language="en"
    )

    storage_provider.save_document(doc1)
    storage_provider.save_document(doc2)

    results = storage_provider.search_documents("Ports")
    assert len(results) == 1
    assert results[0].title == "Clean Architecture Guide"
