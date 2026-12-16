from uuid import uuid4

from fastapi.testclient import TestClient

from app.main import app
from app.core.auth import get_current_user


# Simulate two authenticated users
current_test_user = {
    "id": "user_test_A"
}


# Replace Clerk verification only for this automated test.
# The database and API operations remain real.
def override_current_user():
    return current_test_user["id"]


app.dependency_overrides[get_current_user] = override_current_user


filename = f"ownership_test_{uuid4().hex}.txt"

sample_text = (
    "DocuSage ownership testing. "
    "This document belongs to User A. "
) * 20

document_id = None


try:
    with TestClient(app) as client:

        # -----------------------------------------
        # TEST 1: User A uploads a document
        # -----------------------------------------

        current_test_user["id"] = "user_test_A"

        response = client.post(
            "/documents/upload",
            files={
                "file": (
                    filename,
                    sample_text.encode("utf-8"),
                    "text/plain"
                )
            }
        )

        assert response.status_code == 201, response.text

        document_id = response.json()["document_id"]

        print("Passed: User A uploaded a document")


        # -----------------------------------------
        # TEST 2: User A retrieves the document
        # -----------------------------------------

        response = client.get(
            f"/documents/{document_id}"
        )

        assert response.status_code == 200
        assert response.json()["filename"] == filename

        print("Passed: User A retrieved their document")


        # -----------------------------------------
        # TEST 3: User A lists their documents
        # -----------------------------------------

        response = client.get("/documents")

        assert response.status_code == 200

        user_a_ids = [
            item["id"]
            for item in response.json()["items"]
        ]

        assert document_id in user_a_ids

        print("Passed: User A can see their document")


        # -----------------------------------------
        # TEST 4: Switch to User B
        # -----------------------------------------

        current_test_user["id"] = "user_test_B"


        # User B should not see User A's document
        response = client.get("/documents")

        assert response.status_code == 200

        user_b_ids = [
            item["id"]
            for item in response.json()["items"]
        ]

        assert document_id not in user_b_ids

        print("Passed: User B cannot see User A's document")


        # -----------------------------------------
        # TEST 5: User B tries to retrieve it
        # -----------------------------------------

        response = client.get(
            f"/documents/{document_id}"
        )

        assert response.status_code == 404

        print("Passed: User B cannot retrieve User A's document")


        # -----------------------------------------
        # TEST 6: User B tries to delete it
        # -----------------------------------------

        response = client.delete(
            f"/documents/{document_id}"
        )

        assert response.status_code == 404

        print("Passed: User B cannot delete User A's document")


        # -----------------------------------------
        # TEST 7: User A can still access it
        # -----------------------------------------

        current_test_user["id"] = "user_test_A"

        response = client.get(
            f"/documents/{document_id}"
        )

        assert response.status_code == 200

        print("Passed: User A retains access to their document")


        # -----------------------------------------
        # TEST 8: User A deletes their document
        # -----------------------------------------

        response = client.delete(
            f"/documents/{document_id}"
        )

        assert response.status_code == 200

        print("Passed: User A deleted their document")


        # -----------------------------------------
        # TEST 9: Verify deletion
        # -----------------------------------------

        response = client.get(
            f"/documents/{document_id}"
        )

        assert response.status_code == 404

        print("Passed: Deleted document is inaccessible")


    print("\nAll document ownership tests passed!")


finally:
    # Remove the test-only identity override
    app.dependency_overrides.clear()