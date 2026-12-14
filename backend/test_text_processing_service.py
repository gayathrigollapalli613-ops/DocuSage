from app.services.text_processing_service import chunk_text


# Test 1: Empty input
chunks = chunk_text("")

assert chunks == []

print("Passed: Empty input")


# Test 2: Short text
text = "Welcome to DocuSage."

chunks = chunk_text(text)

assert len(chunks) == 1
assert chunks[0] == text

print("Passed: Short text")


# Test 3: Large text with default settings
text = "A" * 2500

chunks = chunk_text(text)

assert len(chunks) == 3
assert len(chunks[0]) == 1000
assert len(chunks[1]) == 1000
assert len(chunks[2]) == 800

print("Passed: Large text splitting")


# Test 4: Verify chunk overlap
assert chunks[0][-150:] == chunks[1][:150]
assert chunks[1][-150:] == chunks[2][:150]

print("Passed: Chunk overlap")


# Test 5: Custom chunk size and overlap
text = "B" * 500

chunks = chunk_text(
    text,
    chunk_size=200,
    overlap=50
)

assert len(chunks) == 3
assert chunks[0][-50:] == chunks[1][:50]
assert chunks[1][-50:] == chunks[2][:50]

print("Passed: Custom chunk settings")


# Test 6: Whitespace normalization
text = "Hello    DocuSage\n\nWelcome   to AI."

chunks = chunk_text(text)

assert chunks == ["Hello DocuSage Welcome to AI."]

print("Passed: Whitespace normalization")


# Test 7: Invalid chunk size
try:
    chunk_text("Test", chunk_size=0)

except ValueError:
    print("Passed: Invalid chunk size")

else:
    raise AssertionError("Invalid chunk size was accepted!")


# Test 8: Invalid overlap
try:
    chunk_text("Test", chunk_size=100, overlap=100)

except ValueError:
    print("Passed: Invalid overlap")

else:
    raise AssertionError("Invalid overlap was accepted!")


# Test 9: Negative overlap
try:
    chunk_text("Test", chunk_size=100, overlap=-10)

except ValueError:
    print("Passed: Negative overlap")

else:
    raise AssertionError("Negative overlap was accepted!")


print("\nAll text chunking tests passed!")

# Test 10: Chunk boundaries preserve complete words

words = [f"word{i:04d}" for i in range(100)]

text = " ".join(words)

chunks = chunk_text(
    text,
    chunk_size=100,
    overlap=20
)

for chunk in chunks:
    first_word = chunk.split()[0]
    assert first_word in words

print("Passed: Word-boundary preservation")