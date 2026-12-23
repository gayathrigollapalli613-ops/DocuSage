
import sys
sys.path.insert(0, "backend")

from app.services.retrieval_service import cosine_similarity


# Test 1: Identical vectors
vector_a = [1, 2, 3]
vector_b = [1, 2, 3]

score = cosine_similarity(vector_a, vector_b)

print("Test 1 - Identical vectors:", round(score, 4))


# Test 2: Opposite vectors
vector_a = [1, 0]
vector_b = [-1, 0]

score = cosine_similarity(vector_a, vector_b)

print("Test 2 - Opposite vectors:", round(score, 4))


# Test 3: Perpendicular vectors
vector_a = [1, 0]
vector_b = [0, 1]

score = cosine_similarity(vector_a, vector_b)

print("Test 3 - Perpendicular vectors:", round(score, 4))


# Test 4: Zero vector
vector_a = [0, 0]
vector_b = [1, 2]

score = cosine_similarity(vector_a, vector_b)

print("Test 4 - Zero vector:", round(score, 4))


# Test 5: Different dimensions
try:
    cosine_similarity([1, 2], [1, 2, 3])
except ValueError as error:
    print("Test 5 - Different dimensions:", error)
