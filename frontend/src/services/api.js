const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";


export async function apiRequest(path, getToken, options = {}) {
  const token = await getToken();

  if (!token) {
    throw new Error("Your session has expired. Please sign in again.");
  }

  const headers = new Headers(options.headers || {});

  headers.set("Authorization", `Bearer ${token}`);

  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...options,
    headers,
  });

  const contentType = response.headers.get("content-type") || "";

  const result = contentType.includes("application/json")
    ? await response.json()
    : await response.text();

  if (!response.ok) {
    const message =
      typeof result === "object" && result !== null
        ? result.detail || result.message
        : result;

    throw new Error(message || `Request failed: HTTP ${response.status}`);
  }

  return result;
}


// Retrieve the current user's documents
export function getDocuments(getToken) {
  return apiRequest("/documents?limit=100&offset=0", getToken);
}


// Upload a document
export function uploadDocument(file, getToken) {
  const formData = new FormData();

  formData.append("file", file);

  return apiRequest("/documents/upload", getToken, {
    method: "POST",
    body: formData,
  });
}


// Retrieve a document and its chunks
export function getDocument(documentId, getToken) {
  return apiRequest(`/documents/${documentId}`, getToken);
}


// Delete a document
export function deleteDocument(documentId, getToken) {
  return apiRequest(`/documents/${documentId}`, getToken, {
    method: "DELETE",
  });
}