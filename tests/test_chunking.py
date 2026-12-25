from app.services.chunking import chunk_text

def test_chunk_text_returns_content():
    result = chunk_text("a " * 1000, chunk_size=100, overlap=10)
    assert len(result) > 1
    assert all(result)
