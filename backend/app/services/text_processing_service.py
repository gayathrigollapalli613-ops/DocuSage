def chunk_text(
    text: str,
    chunk_size: int = 1000,
    overlap: int = 150
) -> list[str]:
    """Divide text into overlapping chunks at word boundaries."""

    if chunk_size <= 0:
        raise ValueError("Chunk size must be greater than zero.")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError(
            "Overlap must be non-negative and smaller than chunk size."
        )

    text = " ".join(text.split())

    if not text:
        return []

    chunks = []
    start = 0

    while start < len(text):

        end = min(start + chunk_size, len(text))

        # Find a word boundary near the chunk end
        if end < len(text):
            boundary = text.rfind(" ", start, end)

            if boundary > start:
                end = boundary

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end == len(text):
            break

        if overlap == 0:
            start = end
        else:
            desired_start = max(start + 1, end - overlap)

            # Align the next chunk to the beginning of a word
            boundary = text.find(" ", desired_start, end)

            if boundary != -1:
                start = boundary + 1
            else:
                # Fallback for unusually long words
                start = desired_start

    return chunks