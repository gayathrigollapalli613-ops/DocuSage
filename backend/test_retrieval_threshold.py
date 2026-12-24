
import json
import math
import unittest
from unittest.mock import MagicMock, patch

from app.services.retrieval_service import retrieve_relevant_chunks
from app.core.config import settings


class TestRetrievalThreshold(unittest.TestCase):

    def setUp(self):
        self.question_embedding = [1.0] + [0.0] * 767

    def create_chunk(self, score):
        chunk = MagicMock()
        chunk.chunk_index = 0
        chunk.embedding = json.dumps(
            [score, math.sqrt(1 - score**2)] + [0.0] * 766
        )
        return chunk

    @patch("app.services.retrieval_service.get_document_chunks")
    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    def test_score_equal_to_threshold_is_accepted(
        self, mock_embedding, mock_chunks
    ):
        chunk = self.create_chunk(settings.RETRIEVAL_SIMILARITY_THRESHOLD)

        mock_embedding.return_value = self.question_embedding
        mock_chunks.return_value = [chunk]

        results = retrieve_relevant_chunks(
            db=MagicMock(),
            document_id=1,
            owner_id="test-user",
            question="Test question"
        )

        self.assertEqual(len(results), 1)

    @patch("app.services.retrieval_service.get_document_chunks")
    @patch("app.services.retrieval_service.embedding_service.generate_embedding")
    def test_score_below_threshold_is_rejected(
        self, mock_embedding, mock_chunks
    ):
        chunk = self.create_chunk(
            settings.RETRIEVAL_SIMILARITY_THRESHOLD - 0.01
        )

        mock_embedding.return_value = self.question_embedding
        mock_chunks.return_value = [chunk]

        results = retrieve_relevant_chunks(
            db=MagicMock(),
            document_id=1,
            owner_id="test-user",
            question="Test question"
        )

        self.assertEqual(results, [])


if __name__ == "__main__":
    unittest.main()
