import math
import json
import unittest
from types import SimpleNamespace
from unittest.mock import patch

from app.services.retrieval_service import retrieve_relevant_chunks


def create_embedding(index=0):
    """Create a simple 768-dimensional test embedding."""
    embedding = [0.0] * 768
    embedding[index] = 1.0
    return embedding


def create_chunk(chunk_index, embedding):
    """Create a simulated document chunk."""
    return SimpleNamespace(
        chunk_index=chunk_index,
        content=f"Test document content {chunk_index}",
        embedding=embedding
    )


class TestRetrievalQuality(unittest.TestCase):

    def setUp(self):
        self.question_embedding = create_embedding(0)

        self.relevant_chunk = create_chunk(
            0,
            json.dumps(create_embedding(0))
        )

        self.less_relevant_chunk = create_chunk(
            1,
            json.dumps([
                0.7,
                math.sqrt(1 - 0.7 ** 2)] + [0.0] * 766
            )
        )

        self.irrelevant_chunk = create_chunk(
            2,
            json.dumps(create_embedding(1))
        )

    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    @patch("app.services.retrieval_service.get_document_chunks")
    def test_chunks_are_ranked_by_similarity(
        self,
        mock_get_chunks,
        mock_generate_embedding
    ):
        mock_get_chunks.return_value = [
            self.irrelevant_chunk,
            self.less_relevant_chunk,
            self.relevant_chunk
        ]

        mock_generate_embedding.return_value = self.question_embedding

        results = retrieve_relevant_chunks(
            db=None,
            document_id=1,
            owner_id="test_user",
            question="What is the document about?",
            top_k=3
        )

        self.assertEqual(
            [chunk.chunk_index for chunk in results],
            [0, 1]
        )

    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    @patch("app.services.retrieval_service.get_document_chunks")
    def test_top_k_limits_results(
        self,
        mock_get_chunks,
        mock_generate_embedding
    ):
        mock_get_chunks.return_value = [
            self.relevant_chunk,
            self.less_relevant_chunk,
            self.irrelevant_chunk
        ]

        mock_generate_embedding.return_value = self.question_embedding

        results = retrieve_relevant_chunks(
            db=None,
            document_id=1,
            owner_id="test_user",
            question="Test question",
            top_k=2
        )

        self.assertEqual(len(results), 2)

    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    @patch("app.services.retrieval_service.get_document_chunks")
    def test_missing_embeddings_are_skipped(
        self,
        mock_get_chunks,
        mock_generate_embedding
    ):
        missing_embedding_chunk = create_chunk(3, None)

        mock_get_chunks.return_value = [
            missing_embedding_chunk,
            self.relevant_chunk
        ]

        mock_generate_embedding.return_value = self.question_embedding

        results = retrieve_relevant_chunks(
            db=None,
            document_id=1,
            owner_id="test_user",
            question="Test question"
        )

        self.assertEqual(
            [chunk.chunk_index for chunk in results],
            [0]
        )

    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    @patch("app.services.retrieval_service.get_document_chunks")
    def test_malformed_embeddings_are_skipped(
        self,
        mock_get_chunks,
        mock_generate_embedding
    ):
        malformed_chunk = create_chunk(3, "invalid JSON")

        mock_get_chunks.return_value = [
            malformed_chunk,
            self.relevant_chunk
        ]

        mock_generate_embedding.return_value = self.question_embedding

        results = retrieve_relevant_chunks(
            db=None,
            document_id=1,
            owner_id="test_user",
            question="Test question"
        )

        self.assertEqual(
            [chunk.chunk_index for chunk in results],
            [0]
        )

    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    @patch("app.services.retrieval_service.get_document_chunks")
    def test_invalid_embedding_values_are_skipped(
        self,
        mock_get_chunks,
        mock_generate_embedding
    ):
        invalid_values = create_embedding()
        invalid_values[10] = float("nan")

        invalid_chunk = create_chunk(
            3,
            json.dumps(invalid_values)
        )

        mock_get_chunks.return_value = [
            invalid_chunk,
            self.relevant_chunk
        ]

        mock_generate_embedding.return_value = self.question_embedding

        results = retrieve_relevant_chunks(
            db=None,
            document_id=1,
            owner_id="test_user",
            question="Test question"
        )

        self.assertEqual(
            [chunk.chunk_index for chunk in results],
            [0]
        )

    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    @patch("app.services.retrieval_service.get_document_chunks")
    def test_no_valid_embeddings_returns_empty_list(
        self,
        mock_get_chunks,
        mock_generate_embedding
    ):
        mock_get_chunks.return_value = [
            create_chunk(3, None),
            create_chunk(4, "invalid JSON")
        ]

        mock_generate_embedding.return_value = self.question_embedding

        results = retrieve_relevant_chunks(
            db=None,
            document_id=1,
            owner_id="test_user",
            question="Test question"
        )

        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main(verbosity=2)
