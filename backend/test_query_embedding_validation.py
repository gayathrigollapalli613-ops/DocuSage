
import unittest
from unittest.mock import MagicMock, patch

from app.services.retrieval_service import retrieve_relevant_chunks


class TestQueryEmbeddingValidation(unittest.TestCase):

    def run_retrieval_with_embedding(self, embedding):
        with patch(
            "app.services.retrieval_service.get_document_chunks",
            return_value=[]
        ), patch(
            "app.services.retrieval_service.embedding_service.generate_embedding",
            return_value=embedding
        ):
            return retrieve_relevant_chunks(
                db=MagicMock(),
                document_id=1,
                owner_id="test-user",
                question="Test question"
            )

    def test_wrong_embedding_dimensions(self):
        with self.assertRaisesRegex(ValueError, "dimensions"):
            self.run_retrieval_with_embedding([0.1, 0.2])

    def test_nan_embedding_value(self):
        embedding = [float("nan")] + [0.0] * 767

        with self.assertRaisesRegex(ValueError, "invalid values"):
            self.run_retrieval_with_embedding(embedding)

    def test_boolean_embedding_value(self):
        embedding = [True] + [0.0] * 767

        with self.assertRaisesRegex(ValueError, "invalid values"):
            self.run_retrieval_with_embedding(embedding)


if __name__ == "__main__":
    unittest.main()
