# DocuSage
## AI-Powered Research & Knowledge Assistant

**Project Status:** Development in Progress  
**Project Type:** Full-Stack Generative AI Application  
**Development Approach:** Zero-budget / Free-tier services

---

## 1. Project Overview

DocuSage is an AI-powered application that allows users to upload documents and interact with their contents using natural language.

The application extracts and processes uploaded documents, stores their content in a database, retrieves relevant information, and uses Google's Gemini model to generate context-aware answers.

The application currently supports document upload, text extraction, preprocessing and chunking, persistent storage, authenticated document management, Gemini-based semantic retrieval, and document question answering using Retrieval-Augmented Generation (RAG).

Document summarization, keyword and topic extraction, interactive conversation history, and context-aware follow-up questions remain planned improvements.

## 2. Project Objectives

- Upload PDF, DOCX and TXT documents.
- Extract and preprocess document content.
- Store processed content for retrieval.
- Ask natural-language questions about documents.
- Retrieve relevant document chunks.
- Generate context-aware answers using Google Gemini.
- Return supporting document sources with answers.
- Generate short and detailed summaries.
- Extract keywords and important topics.
- Maintain interactive chat history.
- Support follow-up questions.

## 3. Technology Stack

| Component | Technology | Status |
|---|---|---|
| Frontend | React + Vite | Implemented |
| Styling | CSS | Implemented |
| Backend | Python + FastAPI | Implemented |
| AI Model | Google Gemini (`gemini-3.5-flash-lite`) | Integrated and tested |
| Document Processing | pypdf, python-docx | Implemented |
| Text Chunking | Custom Python service | Implemented |
| Embeddings | Gemini Embeddings (`gemini-embedding-001`, 768 dimensions) | Integrated |
| Retrieval | Embedding-based semantic retrieval | Implemented |
| Similarity Calculation | Python cosine similarity | Implemented |
| Database | TiDB Cloud (MySQL-compatible) | Integrated |
| ORM | SQLAlchemy | Implemented |
| Authentication | Clerk | Integrated |
| File Storage | Extracted text, chunks and JSON-serialized embeddings stored in TiDB; no separate object storage | Current approach |
| Version Control | Git + GitHub | Integrated |

**Database decision:** TiDB Cloud Serverless is used for persistent document metadata, extracted text, document chunks and JSON-serialized embeddings. Semantic ranking is currently performed in Python using cosine similarity. A native TiDB vector index/search implementation is not used.

## 4. Project Directory Structure

Current logical project structure:

```text
DocuSage/
├── backend/
│   ├── .venv/
│   ├── app/
│   │   ├── api/
│   │   │   └── routes.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── database.py
│   │   │   └── auth.py
│   │   ├── models/
│   │   │   └── document.py
│   │   ├── services/
│   │   │   ├── document_service.py
│   │   │   ├── text_processing_service.py
│   │   │   ├── processing_service.py
│   │   │   ├── database_service.py
│   │   │   ├── gemini_service.py
│   │   │   ├── retrieval_service.py
│   │   │   └── qa_service.py
│   │   └── main.py
│   ├── backfill_embeddings.py
│   └── test_*.py
├── frontend/
│   └── src/
│       ├── components/
│       │   ├── Navbar.jsx
│       │   ├── Sidebar.jsx
│       │   ├── DocumentCard.jsx
│       │   └── UploadDocument.jsx
│       ├── pages/
│       │   └── Dashboard.jsx
│       ├── services/
│       │   └── api.js
│       ├── App.jsx
│       ├── App.css
│       ├── index.css
│       └── main.jsx
├── docs/
│   └── DocuSage_Project_Documentation.md
├── .env
├── .env.example
├── .gitignore
└── README.md
```

Note: The above is the logical structure of the implemented application. Additional test files and package files are maintained in their respective directories. `.env` and the virtual environment must not be committed to GitHub.

## 5. Development Environment

| Tool | Version |
|---|---|
| Python | 3.12.10 |
| Node.js | 26.13.0 |
| npm | 11.20.0 |
| Git | 2.56.0.windows.3 |
| VS Code | 1.149.1 |
| pip | 25.0.1 |

Project directory:

`C:\Projects\DocuSage`

Python virtual environment:

`backend/.venv`

Activation command:

```powershell
.\backend\.venv\Scripts\Activate.ps1
```

## 6. Development Progress

# Phase 1: Environment Setup

### Milestone 1.1: Software Installation

- Verified Python installation.
- Verified Node.js and npm.
- Verified Git.
- Verified VS Code.
- Selected Python 3.12.10.

**Status: Completed.**

### Milestone 1.2: Project Directory

Created the project directory:

`C:\Projects\DocuSage`

Created:
- backend/
- frontend/
- docs/

**Status: Completed.**

### Milestone 1.3: Python Virtual Environment

Created virtual environment:

`backend/.venv`

Activation command:

```powershell
.\backend\.venv\Scripts\Activate.ps1
```

Verified Python version inside the environment: Python 3.12.10.

Verified virtual environment executable path.

pip version: 25.0.1.

Note: An earlier pip upgrade check encountered a PyPI network timeout. The installed pip version is available and working.

**Status: Completed.**

### Milestone 1.4: Project Documentation

Created the master project documentation.

Established documentation practices for recording:
- Requirements.
- Architecture and technology decisions.
- Implementation milestones.
- Commands and configuration.
- Code explanations.
- Testing results.
- Errors and resolutions.
- Deployment and maintenance.

**Status: Completed.**

### Milestone 1.5: Git and GitHub Setup

- Configured Git global username and email.
- Created the root `.gitignore` file.
- Created the project `README.md`.
- Initialized the local Git repository.
- Staged and committed the initial project files.
- Initial commit ID: `91cbeca`.
- Commit message: `chore: initialize DocuSage project`.
- Renamed the default branch to `main`.
- Connected the local repository to GitHub.
- Successfully pushed the `main` branch to GitHub.
- Verified that the working tree was clean.

GitHub Repository:

https://github.com/gayathrigollapalli613-ops/DocuSage

**Status: Completed.**

### Phase 1 Summary

- Software environment verified.
- Project directory created.
- Python virtual environment configured.
- Master documentation created.
- Git configured.
- Initial commit created.
- GitHub repository connected and code pushed.

**Phase 1 Status: Completed.**

---

# Phase 2: Backend Development

### Milestone 2.1: FastAPI Installation

Installed packages inside the project virtual environment:

- FastAPI: 0.167.0
- Uvicorn: 0.56.0

Verified both packages using `pip show`.

**Status: Completed.**

### Milestone 2.2: Backend Application Structure

Created the initial structure:

```text
backend/
├── app/
│   ├── __init__.py
│   └── main.py
└── .venv/
```

Implemented the initial FastAPI application in `main.py`.

Configured:
- Application title: DocuSage API.
- Application description.
- API version: 1.0.0.
- Root endpoint: GET /.
- Health endpoint: GET /health.

**Status: Completed.**

### Milestone 2.3: First API Server

Started the development server using:

```powershell
python -m uvicorn app.main:app --reload --app-dir backend
```

Verified successful HTTP 200 responses for:
- GET /
- GET /health
- GET /docs

The FastAPI interactive documentation loaded successfully.

Note: The browser favicon request returned 404 because no favicon has been configured. This does not affect API functionality.

**Status: Completed.**

### Milestone 2.4: Centralized Application Configuration

Created:

`backend/app/core/config.py`

Defined centralized settings:
- APP_NAME
- APP_VERSION
- APP_DESCRIPTION

Created a Settings class and settings object.

Verified configuration import successfully.

**Status: Completed.**

### Milestone 2.5: Configuration Integration

Updated `backend/app/main.py` to import settings from `app.core.config`.

Replaced hardcoded FastAPI metadata with centralized configuration values.

Updated the health endpoint to use the configured application name.

Verified successful responses for:
- GET /
- GET /health
- GET /docs
- GET /openapi.json

All requests returned HTTP 200 OK.

**Status: Completed.**

### Milestone 2.6: API Route Organization

Created:

`backend/app/api/routes.py`

Moved the root and health-check endpoints from `main.py` into a separate API router.

Used FastAPI's APIRouter to organize endpoints.

Connected the router to the main FastAPI application using `app.include_router()`.

Verified:
- GET /
- GET /health
- GET /docs

**Status: Completed.**

### Milestone 2.7: Environment Variables and Secure Configuration

Installed:
- pydantic-settings
- python-dotenv

Created project-root environment files:
- `.env`
- `.env.example`

Updated `.gitignore` to exclude `.env` files while allowing `.env.example`.

Updated `backend/app/core/config.py` to use Pydantic BaseSettings and SettingsConfigDict.

Configured the project root path to locate the `.env` file.

Added configuration settings for:
- Gemini API key.
- TiDB database credentials.
- Clerk authentication credentials.
- Authorized frontend origins.
- Database logging configuration.

Verified that application settings load correctly.

Confirmed application metadata:
- Name: DocuSage API.
- Version: 1.0.0.
- Description: AI-Powered Research & Knowledge Assistant.

Verified that the Gemini API key is configured without exposing its value.

**Status: Completed.**

### Milestone 2.8: Document Text Extraction

Installed document-processing libraries:
- pypdf 7.3.1
- python-docx 1.2.0

Installed ReportLab 5.1.3 for generating temporary PDF test documents.

Created:
- `backend/app/services/document_service.py`
- `backend/test_document_service.py`

Implemented extraction functions:
- extract_text_from_pdf()
- extract_text_from_docx()
- extract_text_from_txt()
- extract_text()

DOCX extraction supports paragraphs and tables.

Implemented file-extension checking and unsupported file-type error handling.

Tested PDF, DOCX, TXT and unsupported file extraction using sample documents.

All document extraction tests passed.

Notes:
- ReportLab is currently used for testing.
- OCR for scanned PDFs is not implemented yet.

**Status: Completed.**

### Milestone 2.9: Document Validation and Error Handling

Improved `backend/app/services/document_service.py`.

Added custom exceptions:
- DocumentProcessingError
- EmptyDocumentError
- UnsupportedDocumentTypeError
- InvalidDocumentError

Added validation for:
- Empty uploaded files.
- Unsupported file extensions.
- Malformed PDF documents.
- Malformed DOCX documents.
- Invalid UTF-8 text files.

Added handling for password-protected PDFs. Password-protected PDFs are not supported yet.

Preserved empty extraction results for documents that contain no extractable text.

Updated `backend/test_document_service.py`.

Tested nine scenarios:
- Valid PDF extraction.
- Valid DOCX paragraph and table extraction.
- Valid TXT extraction.
- Empty document.
- Unsupported file extension.
- Malformed PDF.
- Malformed DOCX.
- Invalid UTF-8 text.
- Whitespace-only text.

All tests passed.

Note: OCR for scanned PDFs is not implemented yet.

**Status: Completed.**

### Milestone 2.10: FastAPI Document Upload API

Installed python-multipart 0.0.34.

Created `POST /documents/upload` endpoint in `backend/app/api/routes.py`.

Integrated FastAPI UploadFile with the existing document extraction service.

Supported formats:
- PDF
- DOCX
- TXT

Implemented a maximum upload size of 10 MB.

Implemented HTTP error responses:
- 400: Empty document.
- 413: File exceeds 10 MB.
- 415: Unsupported file type.
- 422: Invalid document.

Verified successful uploads:
- TXT
- PDF
- DOCX

Verified error handling:
- Unsupported PNG.
- Empty TXT.
- Malformed PDF.
- Oversized TXT.

**Status: Completed.**

### Milestone 2.11: Text Preprocessing and Chunking

Created:
- `backend/app/services/text_processing_service.py`
- `backend/test_text_processing_service.py`

Implemented the `chunk_text()` function.

Features:
- Configurable chunk size.
- Configurable chunk overlap.
- Whitespace normalization.
- Empty input handling.
- Chunk-size validation.
- Overlap validation.

Initial configuration:
- Chunk size: 1000 characters.
- Chunk overlap: 150 characters.

Tested:
- Empty input.
- Short text.
- Large text splitting.
- Chunk overlap.
- Custom chunk settings.
- Whitespace normalization.
- Invalid chunk size.
- Invalid overlap.
- Negative overlap.

All nine tests passed.

Note: Character-based chunking is currently implemented. Token-based chunking is a future improvement.

**Status: Completed.**

### Milestone 2.12: Combined Document Processing Pipeline

Created:
- `backend/app/services/processing_service.py`
- `backend/test_processing_service.py`

Implemented `process_document()`.

Combined the existing document extraction and text chunking services.

Processing workflow:
1. Accept filename and file content.
2. Extract text using document_service.py.
3. Divide extracted text using text_processing_service.py.
4. Generate sequential chunk indexes.
5. Return structured processing results.

Returned information:
- Filename.
- Extracted text.
- Character count.
- Chunk count.
- Indexed text chunks.

Tested the complete pipeline with:
- PDF.
- DOCX.
- TXT.

Test results:
- PDF: 3,799 characters, 5 chunks.
- DOCX: 3,799 characters, 5 chunks.
- TXT: 3,799 characters, 5 chunks.

All pipeline integration tests passed.

**Status: Completed.**

### Milestone 2.13: Integrated Document Processing API

Updated `backend/app/api/routes.py` to use the combined `process_document()` service.

The document upload API returns:
- Filename.
- Extracted text.
- Character count.
- Chunk count.
- Indexed text chunks.

Updated text chunking to prefer word boundaries while retaining overlapping context.

Documented expected HTTP error responses in the FastAPI OpenAPI schema.

Verified PDF, DOCX and TXT uploads through Swagger.

Verified:
- 10 chunking scenarios.
- PDF processing.
- DOCX processing.
- TXT processing.

All tests passed.

**Status: Completed.**

### Milestone 2.17: Persistent Document Storage

Integrated TiDB Cloud with the FastAPI backend.

Created:
- `backend/app/models/document.py`
- `backend/app/services/database_service.py`

Updated:
- `backend/app/core/database.py`
- `backend/app/api/routes.py`

Implemented SQLAlchemy ORM models:
- Document
- DocumentChunk

Implemented database session management using SessionLocal and get_db().

Implemented transactional document storage:
- Save document metadata.
- Save extracted document text.
- Save indexed document chunks.
- Roll back failed transactions.

Implemented document management APIs:
- POST /documents/upload
- GET /documents
- GET /documents/{document_id}
- DELETE /documents/{document_id}

Verified:
- Database connection.
- Document insertion.
- Chunk insertion.
- Retrieval across database sessions.
- Transaction rollback.
- Document listing.
- Document retrieval.
- Document deletion.
- Automatic associated chunk deletion.

TiDB Cloud database and required tables were verified successfully.

**Status: Completed.**

### Milestone 2.18: Authentication and Document Ownership

Integrated Clerk authentication with FastAPI.

Configured:
- Clerk Secret Key.
- Clerk JWT verification through remote JWKS.
- Authorized frontend origins.

Created:
- `backend/app/core/auth.py`
- `backend/test_document_ownership.py`

Implemented:
- require_auth()
- get_current_user()

Verified real Clerk authentication through React:
- Session token obtained successfully.
- FastAPI verified the token.
- Authenticated Clerk user ID returned.

Updated document APIs to enforce ownership:
- POST /documents/upload
- GET /documents
- GET /documents/{document_id}
- DELETE /documents/{document_id}

Tested nine ownership scenarios using simulated authenticated identities.

Additionally, performed real two-account frontend testing.

Verified that:
- One user can access their own documents.
- A second user cannot access the first user's documents.
- Document isolation works across accounts.

**Status: Completed.**

### Phase 2 Summary

- FastAPI backend established.
- Centralized configuration implemented.
- Document extraction completed.
- Document validation implemented.
- Upload API created.
- Text chunking implemented.
- Combined document processing pipeline created.
- TiDB Cloud integrated.
- SQLAlchemy models and database services implemented.
- Clerk authentication integrated.
- Document ownership enforcement implemented.

**Phase 2 Status: Completed.**

---

# Phase 3: Frontend Development

### Milestone 3.1: React Frontend Setup

Created the React frontend using Vite.

Configured:
- React.
- Vite.
- JavaScript.
- CSS.
- npm.

Verified that the Vite development server starts successfully.

Development server command:

```powershell
cd frontend
npm run dev
```

Verified the frontend at:

`http://localhost:5173/`

**Status: Completed.**

### Milestone 3.2: Frontend Dashboard Components

Created reusable React components inside `frontend/src/components/`:

- `Navbar.jsx` – Displays the application navigation bar and user profile.
- `Sidebar.jsx` – Provides dashboard navigation.
- `DocumentCard.jsx` – Displays individual document information and actions.
- `UploadDocument.jsx` – Provides the document upload interface.

Created the dashboard page:

`frontend/src/pages/Dashboard.jsx`

Implemented:
- Overview section.
- Documents section.
- Document upload interface.
- Document listing and management interface.

**Status: Completed.**

### Milestone 3.3: Clerk Authentication Integration with React

Integrated Clerk authentication into the React frontend.

Implemented and verified:
- Sign In interface.
- Sign Up interface.
- Authentication status checking.
- Dashboard access after successful authentication.
- Clerk user profile button.
- Authenticated session integration using Clerk's useAuth hook.

Updated:

`frontend/src/App.jsx`

Configured frontend environment variables in:

`frontend/.env.local`

Environment variables:
- VITE_CLERK_PUBLISHABLE_KEY
- VITE_API_BASE_URL

Sensitive credentials are maintained in environment files and excluded from Git tracking.

**Status: Completed.**

### Milestone 3.4: Frontend Styling and Dashboard UI

Implemented styling for the DocuSage dashboard.

Updated:
- `frontend/src/index.css`
- `frontend/src/App.css`

Verified the welcome page, navigation, dashboard sections, document interface and user profile area in the browser.

**Status: Completed.**

### Milestone 3.5: Frontend Validation and Build Testing

Executed ESLint validation:

```powershell
npm run lint
```

Result:
- No linting errors.

Executed the production build:

```powershell
npm run build
```

Build results:
- Vite production build completed successfully.
- 91 modules transformed.
- CSS and JavaScript assets generated.
- No build errors.

Started the development server:

```powershell
npm run dev
```

Verified successful frontend startup using Vite.

**Status: Completed.**

### Milestone 3.6: Dashboard Authentication and UI Verification

Performed manual browser testing of the DocuSage frontend.

Verified:
- Welcome page displayed successfully.
- Clerk Sign In and Sign Up interfaces displayed.
- Successful authentication.
- Dashboard displayed after authentication.
- Clerk user profile button displayed.
- Documents section displayed successfully.

**Status: Completed.**

### Phase 3 Summary

- React frontend initialized using Vite.
- Reusable dashboard components created.
- Dashboard page implemented.
- Clerk authentication integrated with React.
- Authenticated dashboard access verified.
- Frontend styling implemented.
- ESLint validation passed.
- Production build completed successfully.
- Dashboard UI manually tested.

**Phase 3 Status: Completed.**

---

# Phase 4: End-to-End Document Management Integration

### Milestone 4.1: Frontend API Service

Created and configured:

`frontend/src/services/api.js`

Implemented API helper functions:
- apiRequest()
- getDocuments()
- uploadDocument()
- getDocument()
- deleteDocument()

Implemented authenticated requests using Clerk session tokens.

**Status: Completed.**

### Milestone 4.2: Clerk Token Integration

Connected Clerk authentication tokens with the FastAPI backend.

Configured the frontend API service to:
- Retrieve the current session token.
- Add the Bearer authorization header.
- Send authenticated HTTP requests.
- Handle API error responses.

Verified authenticated communication between React and FastAPI.

**Status: Completed.**

### Milestone 4.3: Frontend Document Upload

Integrated the upload interface with the backend document upload endpoint.

Tested document uploads through the React dashboard.

Verified:
- Upload success.
- Correct filename.
- Document processing.
- Document appearance in the dashboard.

**Status: Completed.**

### Milestone 4.4: Document Processing and Database Integration

Verified the complete upload workflow:

1. React sends the uploaded document.
2. FastAPI receives the file.
3. Document text is extracted.
4. Extracted text is divided into chunks.
5. Document metadata and chunks are stored in TiDB Cloud.
6. The API returns document information.

**Status: Completed.**

### Milestone 4.5: Document Listing and Retrieval

Verified:
- Uploaded documents appear in the dashboard.
- Correct document filenames are displayed.
- Individual document details can be opened.
- Extracted text is displayed.
- Stored document chunks are visible.

**Status: Completed.**

### Milestone 4.6: Document Persistence

Refreshed the browser after uploading a document.

Verified that the document remained available after refresh.

This confirmed that document information was persisted in TiDB Cloud rather than only stored in frontend state.

**Status: Completed.**

### Milestone 4.7: Document Deletion

Tested document deletion through the frontend.

Verified:
- Document deletion succeeded.
- Deleted document disappeared from the dashboard.
- Deleted document remained absent after browser refresh.

**Status: Completed.**

### Milestone 4.8: End-to-End Integration and Ownership Testing

Performed end-to-end testing of the document management workflow.

Verified:
- Authenticated document upload.
- Document processing.
- Database storage.
- Document listing.
- Individual document retrieval.
- Document persistence.
- Document deletion.
- User-specific document access.
- Cross-account document isolation.

Real two-account testing confirmed that users cannot access documents belonging to another account.

**Status: Completed.**

### Phase 4 Summary

- React and FastAPI integration completed.
- Clerk token integration verified.
- Frontend document upload completed.
- Document processing and TiDB storage verified.
- Document listing and retrieval verified.
- Document persistence verified.
- Document deletion verified.
- Cross-account document isolation verified.

**Phase 4 Status: Completed.**

---

# Phase 5: Gemini Integration and Retrieval-Augmented Generation (RAG)

## Milestone 5.1: Gemini API Configuration

Created a Google AI Studio project named DocuSage.

Generated a Gemini API key and configured it in the project-root `.env` file.

Updated:

`backend/app/core/config.py`

Added:

`GEMINI_API_KEY`

Installed the Google Gen AI Python SDK:

`google-genai`

Verified that the application loads the Gemini API key configuration without exposing the actual key.

**Status: Completed.**

## Milestone 5.2: Gemini Service Implementation

Created:

`backend/app/services/gemini_service.py`

Implemented the `GeminiService` class.

Implemented:
- Gemini client initialization.
- API key validation.
- Text generation using the Gemini model.
- `generate_response()` method.

Configured the model:

`gemini-3.5-flash-lite`

Tested Gemini API integration using:

`backend/test_gemini.py`

Generated a successful response explaining artificial intelligence.

Note: The initially selected gemini-2.5-flash model returned a 404 availability error for the configured account. The working model was changed following the API error guidance.

**Status: Completed.**

## Milestone 5.3: Database Chunk Retrieval

Updated:

`backend/app/services/database_service.py`

Implemented:

`get_document_chunks()`

The function retrieves document chunks using:
- Database session.
- Document ID.
- Authenticated owner ID.

Implemented ordering by chunk index.

Ensured that only chunks belonging to a document owned by the authenticated user can be retrieved.

Tested retrieval using a previously uploaded document.

Verified that the expected document chunk was returned.

**Status: Completed.**

## Milestone 5.4: Keyword-Based Relevance Retrieval

Created:

`backend/app/services/retrieval_service.py`

Implemented:

`retrieve_relevant_chunks()`

Features:
- Extract question keywords.
- Extract document chunk keywords.
- Compare keywords.
- Calculate keyword overlap scores.
- Rank relevant chunks.
- Return the highest-scoring chunks.

Added validation for:
- Empty questions.
- Invalid top_k values.

Created:

`backend/test_retrieval_relevance.py`

Tested questions:
- What is DocuSage?
- How does DocuSage process uploaded documents?

Verified that the relevant document chunk was retrieved.

Note: This is an initial keyword-based retrieval implementation. It does not yet perform semantic similarity search.

**Status: Completed.**

## Milestone 5.5: Retrieval-Augmented Question Answering Service

Created:

`backend/app/services/qa_service.py`

Implemented:

`answer_document_question()`

Integrated:
- Database chunk retrieval.
- Keyword-based relevance retrieval.
- Document context preparation.
- Gemini response generation.
- Supporting source information.

Implemented prompt instructions to:
- Answer using the supplied document context.
- Avoid inventing information.
- Avoid outside knowledge.
- Indicate when the context does not contain an answer.
- Provide clear explanations.
- Reference supporting chunk numbers where appropriate.

Created:

`backend/test_qa_service.py`

Tested:

Question:

`What is DocuSage?`

Successfully generated a Gemini answer describing DocuSage as an AI-powered research and knowledge assistant.

Verified that the response included:
- Generated answer.
- Supporting chunk index.
- Supporting document content.

Note: Prompt instructions encourage grounded answers but do not guarantee that a generative model will never produce unsupported claims. Retrieval quality and answer grounding require further evaluation.

**Status: Completed.**

## Milestone 5.6: FastAPI Document Question Answering Endpoint

Updated:

`backend/app/api/routes.py`

Added the request model:

`AskQuestionRequest`

Implemented the API endpoint:

`POST /documents/{document_id}/ask`

Integrated:
- Clerk authentication.
- Database session management.
- Document ownership verification.
- Existing QA service.
- Gemini answer generation.

Implemented:
- Empty question validation.
- Document ownership checking.
- HTTP 404 for documents not found or not owned by the authenticated user.
- Error handling for invalid questions.
- Safe error response for unexpected QA failures.

Tested the endpoint through FastAPI Swagger documentation.

Initially encountered:

`SESSION_TOKEN_MISSING`

Resolved the issue by authorizing Swagger using a valid Clerk session token.

Successfully tested the question:

`What is DocuSage?`

Verified successful response containing:
- Gemini-generated answer.
- Supporting source chunk.
- Source chunk content.

Example response:

```json
{
  "answer": "Based on the provided document, DocuSage is an AI-powered research and knowledge assistant that allows users to upload documents, extract text, split content into chunks, and store document information (Chunk 0).",
  "sources": [
    {
      "chunk_index": 0,
      "content": "DocuSage Integration Test DocuSage is an AI-powered research and knowledge assistant. It allows users to upload documents, extract text, split content into chunks, and store document information. The application uses React for the frontend, FastAPI for the backend, Clerk for authentication, and TiDB Cloud for database storage."
    }
  ]
}
```

**Verification results:**
- Clerk authentication: Passed.
- Document ownership verification: Implemented.
- TiDB chunk retrieval: Passed.
- Keyword-based relevance retrieval: Passed.
- Gemini answer generation: Passed.
- Supporting source response: Passed.

**Status: Completed.**

## Milestone 5.7: Semantic Search Using Gemini Embeddings

**Objective:** Improve document retrieval by retrieving chunks based on semantic meaning rather than relying only on keyword overlap.

### 5.7.1: Gemini Embedding Service

Created:

`backend/app/services/embedding_service.py`

Implemented:
- Gemini embedding model: `gemini-embedding-001`.
- Output dimensionality: 768.
- Document embeddings using `RETRIEVAL_DOCUMENT`.
- Question embeddings using `RETRIEVAL_QUERY`.
- Input and response validation.
- `EmbeddingGenerationError` for embedding-generation failures.

**Verification:** `backend/test_embedding_service.py` successfully generated an embedding and verified that it contained 768 dimensions.

**Status: Completed.**

### 5.7.2: TiDB Schema and SQLAlchemy Model Update

Added a nullable `embedding` column to the `document_chunks` table:

```sql
ALTER TABLE document_chunks
ADD COLUMN embedding LONGTEXT NULL;
```

Updated `backend/app/models/document.py` to map the column using SQLAlchemy's `LONGTEXT` type.

Embeddings are serialized as JSON text before being stored in TiDB. The implementation stores the vectors with their corresponding document chunks; it does not create a native vector index.

**Verification:** Confirmed that the ORM model includes the embedding column and that the database schema accepts the stored embeddings.

**Status: Completed.**

### 5.7.3: Automatic Embedding Generation During Upload

Updated:

`backend/app/services/database_service.py`

For each processed document chunk:
1. Generate an embedding using `RETRIEVAL_DOCUMENT`.
2. Serialize the embedding as JSON.
3. Store the embedding alongside the chunk content.
4. Handle embedding-generation failures during upload.

**Verification:** Uploaded a test document and confirmed in TiDB that the stored chunk contained a 768-dimensional embedding.

**Status: Completed.**

### 5.7.4: Backfill Existing Document Embeddings

Created:

`backend/backfill_embeddings.py`

Implemented a backfill script that:
- Finds chunks whose `embedding` column is `NULL`.
- Generates embeddings for pending chunks.
- Stores the generated embeddings.
- Commits successful updates.
- Rolls back the transaction if an error occurs.

**Verification:** Ran the backfill and confirmed that both existing chunks had embeddings and that zero chunks remained pending.

**Status: Completed.**

### 5.7.5: Semantic Retrieval Using Cosine Similarity

Replaced the earlier keyword-based retrieval implementation in:

`backend/app/services/retrieval_service.py`

Implemented:
- Generate an embedding for the user's question using `RETRIEVAL_QUERY`.
- Load the authenticated user's chunks for the requested document.
- Parse stored JSON embeddings.
- Calculate cosine similarity between the question embedding and each valid chunk embedding.
- Rank chunks by similarity.
- Return the top three chunks by default.

Added defensive handling to skip stored embeddings that are missing, malformed, have an incorrect dimensionality, contain non-numeric values, or contain non-finite values.

Created:

`backend/test_cosine_similarity.py`

Verified:
- Identical vectors produce similarity `1.0`.
- Opposite vectors produce similarity `-1.0`.
- Perpendicular vectors produce similarity `0.0`.
- A zero vector returns `0.0`.
- Mismatched dimensions raise a validation error.

**Verification:** The cosine-similarity test cases passed. The semantic retrieval and question-answering flows were also exercised with real Gemini and TiDB services.

**Testing limitation:** The initial semantic ranking test used a document containing a single chunk. Multi-chunk ranking quality and similarity-threshold tuning have not yet been comprehensively evaluated. No similarity threshold is currently applied; the service returns the highest-ranked valid chunks up to `top_k`.

**Status: Implementation and initial verification completed.**

### 5.7.6: Semantic Retrieval and Grounded Q&A Verification

Tested the authenticated `POST /documents/{document_id}/ask` endpoint with questions phrased differently from the document wording.

Verified:
- A question about the technologies used by DocuSage returned information grounded in the uploaded document.
- A differently worded question about identity and access protection retrieved relevant document information.
- A question about annual revenue, which was not present in the document, was answered as unavailable rather than being invented.
- The API returned answer text and source-chunk information.

**Testing note:** In the out-of-document question test, the API still returned the highest-ranked chunk as a source. The model's answer correctly indicated that the requested information was absent. A relevance threshold and improved no-match handling remain possible future improvements.

**Status: Initial verification completed.**

### Phase 5.7 Testing Summary

The following areas were tested during this phase:
- Gemini embedding generation and 768-dimensional output.
- TiDB schema and SQLAlchemy model mapping.
- Embedding storage during document upload.
- Backfill of existing chunks.
- Cosine similarity edge cases.
- Semantic retrieval and relevance checks.
- Grounded question answering through the authenticated API.
- Document ownership and cross-account isolation.
- Document extraction, processing and chunking.
- TiDB connectivity and persistence.

The project contains separate test scripts for these areas. Not every test script was executed during this verification cycle; the retrieval-service database helper script was reviewed but not run as part of the final test pass.

**Phase 5.7 Status: Implementation, initial verification, Git commit, and push to both GitHub repositories completed.**

## Phase 5 Summary

Completed:
- Gemini API configuration.
- Gemini text-generation service.
- Database chunk retrieval with owner filtering.
- Initial keyword-based retrieval implementation.
- RAG question-answering service.
- Authenticated FastAPI document Q&A endpoint.
- Gemini embedding service.
- Embedding storage in TiDB.
- Backfill of existing document embeddings.
- Cosine-similarity-based semantic retrieval.
- Initial semantic retrieval and grounded Q&A verification.

Future improvements:
- Evaluate semantic ranking across documents containing multiple chunks.
- Assess relevance thresholds and no-match handling.
- Improve retrieval quality and evaluation coverage.

**Phase 5 Status: Implementation, verification, and Git synchronization completed.**

---

# Phase 6: Retrieval Quality & Reliability

## 6.1 Retrieval Evaluation

The evaluation used one synthetic document containing only two chunks. Results are preliminary and should not be considered production-level retrieval validation.

Created a retrieval evaluation dataset containing seven topic sections covering:
- DocuSage overview
- Document processing
- Authentication and security
- Database architecture
- Semantic search
- Question answering
- Frontend architecture

Evaluated five relevant questions and five unrelated questions using actual Gemini query embeddings and stored document embeddings.

Evaluation document:
- Filename: evaluation_sample.txt
- Document ID: 10120001
- Stored chunks: 2

## 6.2 Similarity Threshold

Introduced configurable retrieval threshold:

RETRIEVAL_SIMILARITY_THRESHOLD = 0.59

Configuration added to:
- backend/app/core/config.py
- .env.example

Chunks below the threshold are excluded before ranking and top-k selection.

Observed evaluation:
- Lowest relevant similarity: 0.590361
- Highest irrelevant similarity: 0.565335
- Threshold: 0.59

All five relevant and five unrelated evaluation questions were correctly separated in this sample.

Note: The threshold is provisional. Further evaluation across larger and more diverse documents is required before treating it as production-validated.

## 6.3 Embedding Validation

Added validation for generated question embeddings:
- Correct embedding dimensions (768).
- Numeric values only.
- Finite values required.
- Boolean values rejected.

Invalid query embeddings raise ValueError instead of proceeding to similarity calculations.

Stored document embeddings are also checked for valid JSON, dimensions and finite numeric values.

## 6.4 Automated Testing

Created:
- backend/test_retrieval_quality.py
- backend/test_retrieval_threshold.py
- backend/test_query_embedding_validation.py

Verified results:

| Test suite | Passed |
|---|---:|
| Retrieval quality | 6/6 |
| Threshold validation | 2/2 |
| Query embedding validation | 3/3 |
| Total | 11/11 |

Cosine similarity was separately checked using five standalone test cases:
- Identical vectors
- Opposite vectors
- Perpendicular vectors
- Zero vector
- Dimension mismatch

All five produced expected results.

## 6.5 Live API Verification

Verified POST /documents/{document_id}/ask through FastAPI Swagger UI.

Relevant question:
- Returned a document-grounded Gemini answer.
- Returned supporting source chunks.

Unrelated question:
- Returned the no-relevant-information fallback.
- Returned an empty sources array.

## 6.6 Limitations and Future Improvements

- The evaluation dataset currently contains only two chunks.
- The threshold needs broader evaluation.
- Retrieval currently uses Python cosine similarity rather than a database vector index.
- The frontend does not yet include an interactive Q&A interface.

**Phase 6 Status: Core implementation and verification completed. Documentation and Git synchronization pending.**

---

# 7. Current Application Capabilities

The following capabilities have been implemented and tested:

| Feature | Status |
|---|---|
| User registration and login | Completed |
| Clerk authentication | Completed |
| Dashboard | Completed |
| PDF upload | Completed |
| DOCX upload | Completed |
| TXT upload | Completed |
| Text extraction | Completed |
| Text preprocessing | Completed |
| Document chunking | Completed |
| TiDB persistent storage | Completed |
| Document listing | Completed |
| Document retrieval | Completed |
| Document deletion | Completed |
| User document isolation | Completed |
| Gemini API integration | Completed |
| Keyword-based retrieval | Superseded by semantic retrieval |
| Document question answering service | Completed |
| FastAPI Q&A endpoint | Completed |
| Supporting source chunks | Completed |
| Gemini embedding generation | Completed |
| Semantic search using cosine similarity | Implemented and initially verified |
| Document summarization | Planned |
| Keyword and topic extraction | Planned |
| Interactive chat history | Planned |
| Follow-up question support | Planned |

---

# 8. API Endpoint Reference

Current backend API endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | API welcome response |
| GET | `/health` | Health check |
| POST | `/documents/upload` | Upload and process a document |
| GET | `/documents` | List authenticated user's documents |
| GET | `/documents/{document_id}` | Retrieve document and chunks |
| DELETE | `/documents/{document_id}` | Delete an owned document |
| GET | `/auth/me` | Retrieve authenticated user information |
| POST | `/documents/{document_id}/ask` | Ask a question about an uploaded document |

Interactive API documentation:

`http://127.0.0.1:8000/docs`

---

# 9. Development Log

All future implementation milestones will be recorded here, including:

- Purpose of each implementation.
- Commands and configuration.
- Code explanations.
- Testing results.
- Errors and resolutions.
- Deployment changes.
- Architecture and technology decisions.

Only verified milestones will be marked as completed.

---

# 10. Deployment

Deployment configuration will be documented after application development and testing.

Deployment considerations:
- Frontend hosting.
- Backend hosting.
- Database connectivity.
- Environment variable configuration.
- Clerk production configuration.
- Gemini API configuration.
- HTTPS and security.
- Free-tier limitations and service availability.

The zero-budget objective will guide hosting decisions, but free-tier availability and usage limits may change.

---

# 11. Maintenance

Maintenance procedures, troubleshooting, dependency updates and future improvements will be recorded here.

Important maintenance responsibilities:
- Keep API credentials private.
- Never commit `.env` files.
- Monitor Gemini API usage and quotas.
- Monitor database usage.
- Update Python and JavaScript dependencies carefully.
- Test authentication and document ownership after security changes.
- Maintain database backups where supported.
- Verify application functionality after deployment changes.

---

# 12. Future Development Roadmap

Planned improvements:

1. Evaluate semantic retrieval across documents containing multiple chunks.
2. Improve relevance thresholds and no-match handling.
3. Short and detailed document summarization.
4. Keyword and topic extraction.
5. Interactive document chat interface.
6. Conversation history.
7. Context-aware follow-up questions.
8. Improved document processing and validation.
9. OCR support for scanned PDFs.
10. Production deployment and security hardening.
11. Performance and scalability improvements.
12. Comprehensive application testing.

---

**Last documented development milestone: Phase 5.7 – Semantic Search Using Gemini Embeddings (initial implementation and verification completed).**

**Current development focus: Review, commit and push Phase 5.7 changes, followed by multi-chunk retrieval evaluation.**