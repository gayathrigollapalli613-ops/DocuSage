
# DocuSage
## AI-Powered Research & Knowledge Assistant

**Project Status:** Development in Progress  
**Project Type:** Full-Stack Generative AI Application  
**Development Approach:** Zero-budget / Free-tier services

---

## 1. Project Overview

DocuSage is an AI-powered application that allows
users to upload documents and interact with their
contents using natural language.

The application will retrieve relevant information
from uploaded documents and use a Generative AI
model to provide context-aware answers.

## 2. Project Objectives

- Upload PDF, DOCX and TXT documents.
- Extract and preprocess document content.
- Store processed content for retrieval.
- Ask natural-language questions about documents.
- Generate short and detailed summaries.
- Extract keywords and important topics.
- Maintain interactive chat history.
- Support follow-up questions.

## 3. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React + Vite |
| Styling | Tailwind CSS |
| Backend | Python + FastAPI |
| AI Model | Google Gemini |
| Document Processing | PyMuPDF, python-docx |
| Embeddings | Gemini Embeddings |
| Database | Supabase PostgreSQL |
| Vector Search | pgvector |
| Authentication | Supabase Auth |
| File Storage | Supabase Storage |
| Version Control | Git + GitHub |

## 4. Project Directory Structure

```text
DocuSage/
├── backend/
│   └── .venv/
├── frontend/
├── docs/
│   └── DocuSage_Project_Documentation.md
└── .gitignore
```

## 5. Development Environment

| Tool | Version |
|---|---|
| Python | 3.12.10 |
| Node.js | 26.13.0 |
| npm | 11.20.0 |
| Git | 2.56.0.windows.3 |
| VS Code | 1.149.1 |
| pip | 25.0.1 |

## 6. Development Progress

### Phase 1: Environment Setup

#### Milestone 1.1: Software Installation

- Verified Python installation.
- Verified Node.js and npm.
- Verified Git.
- Verified VS Code.
- Selected Python 3.12.10.

Status: Completed.

#### Milestone 1.2: Project Directory

Created the project directory:

`C:\Projects\DocuSage`

Created:
- backend/
- frontend/
- docs/

Status: Completed.

#### Milestone 1.3: Python Virtual Environment

Created virtual environment:

`backend/.venv`

Activation command:

```powershell
.\backend\.venv\Scripts\Activate.ps1
```

Verified Python version inside the environment:
Python 3.12.10.

Verified virtual environment executable path.

pip version: 25.0.1.

Note: pip upgrade check encountered a PyPI network timeout.
Existing pip installation is available.

Status: Environment verified; pip upgrade check pending.

#### Milestone 1.4: Project Documentation

Created the master project documentation.

Status: In Progress.

## 7. Development Log

All future implementation milestones will be recorded here,
including:

- Purpose of each implementation.
- Commands and configuration.
- Code explanations.
- Testing results.
- Errors and resolutions.
- Deployment changes.

## 8. Deployment

Deployment configuration will be documented
after application development and testing.

## 9. Maintenance

Maintenance procedures, troubleshooting,
dependency updates and future improvements
will be recorded here.


### Milestone 1.5: Git and GitHub Setup

- Configured Git global username and email.
- Created the root `.gitignore` file.
- Created the project `README.md`.
- Initialized the local Git repository.
- Staged and committed the initial project files.
- Commit ID: `91cbeca`
- Commit message: `chore: initialize DocuSage project`
- Renamed the default branch to `main`.
- Connected the local repository to GitHub.
- Successfully pushed the `main` branch to GitHub.
- Verified that the working tree was clean.

GitHub Repository:
https://github.com/gayathrigollapalli613-ops/DocuSage

Status: Completed.

### Phase 1 Summary

- Software environment verified.
- Project directory created.
- Python virtual environment configured.
- Master documentation created.
- Git configured.
- Initial commit created.
- GitHub repository connected and code pushed.

Status: Completed.


## Phase 2: Backend Development

### Milestone 2.1: FastAPI Installation

Installed packages inside the project virtual environment:

- FastAPI: 0.167.0
- Uvicorn: 0.56.0

Verified both packages using `pip show`.

Status: Completed.

### Milestone 2.2: Backend Application Structure

Created the following structure:

backend/
├── app/
│   ├── __init__.py
│   └── main.py
└── .venv/

Implemented the initial FastAPI application in `main.py`.

Configured:
- Application title: DocuSage API
- Application description
- API version: 1.0.0
- Root endpoint: GET /
- Health endpoint: GET /health

Status: Completed.

### Milestone 2.3: First API Server

Started the development server using:

`python -m uvicorn app.main:app --reload --app-dir backend`

Verified successful HTTP 200 responses for:

- GET /
- GET /health
- GET /docs

The FastAPI interactive documentation loaded successfully.

Note: The browser favicon request returned 404 because no favicon has been configured. This does not affect API functionality.

Status: Completed.


### Milestone 2.4: Centralized Application Configuration

Created `backend/app/core/config.py`.

Defined centralized settings:
- APP_NAME
- APP_VERSION
- APP_DESCRIPTION

Created a Settings class and settings object.

Verified configuration import successfully.

Status: Completed.

### Milestone 2.5: Configuration Integration

Updated `backend/app/main.py` to import settings
from `app.core.config`.

Replaced hardcoded FastAPI metadata with centralized
configuration values.

Updated the health endpoint to use the configured
application name.

Verified successful responses for:
- GET /
- GET /health
- GET /docs
- GET /openapi.json

All requests returned HTTP 200 OK.
JSON responses confirmed by developer.

Status: Completed.

### Milestone 2.6: API Route Organization

Created `backend/app/api/routes.py`.

Moved the root and health-check endpoints
from `main.py` into a separate API router.

Used FastAPI's APIRouter to organize endpoints.

Connected the router to the main FastAPI
application using app.include_router().

Verified the following endpoints:
- GET /
- GET /health
- GET /docs

All endpoints are working successfully.

Status: Completed.

### Milestone 2.7: Environment Variables and Secure Configuration

Installed configuration packages:
- pydantic-settings
- python-dotenv

Created project-root environment files:
- .env
- .env.example

Updated .gitignore to exclude .env files
while allowing .env.example.

Updated backend/app/core/config.py to use
Pydantic BaseSettings and SettingsConfigDict.

Configured the project root path to locate
the .env file.

Added the GEMINI_API_KEY setting.
The API key is currently empty.

Verified that application settings load correctly.

Verified FastAPI endpoints:
- GET /
- GET /health
- GET /docs

Confirmed application metadata:
- Name: DocuSage API
- Version: 1.0.0
- Description: AI-Powered Research & Knowledge Assistant

Status: Completed.

### Milestone 2.8: Document Text Extraction

Installed document-processing libraries:
- pypdf 7.3.1
- python-docx 1.2.0

Installed ReportLab 5.1.3 for generating
temporary PDF test documents.

Created:
- backend/app/services/document_service.py
- backend/test_document_service.py

Implemented extraction functions:
- extract_text_from_pdf()
- extract_text_from_docx()
- extract_text_from_txt()
- extract_text()

DOCX extraction supports paragraphs and tables.

Implemented file-extension checking and
unsupported file-type error handling.

Tested PDF, DOCX, TXT, and unsupported
file extraction using sample documents.

All document extraction tests passed.

Note:
- ReportLab is currently used only for testing.
- OCR for scanned PDFs is not implemented yet.
- Advanced document validation is pending.

Status: Completed.

### Milestone 2.9: Document Validation and Error Handling

Improved backend/app/services/document_service.py.

Added custom exceptions:
- DocumentProcessingError
- EmptyDocumentError
- UnsupportedDocumentTypeError
- InvalidDocumentError

Added validation for:
- Empty uploaded files
- Unsupported file extensions
- Malformed PDF documents
- Malformed DOCX documents
- Invalid UTF-8 text files

Added handling for password-protected PDFs.
Password-protected PDFs are not supported yet.

Preserved empty extraction results for documents
that contain no extractable text.

Updated backend/test_document_service.py.

Tested nine scenarios:
- Valid PDF extraction
- Valid DOCX paragraph and table extraction
- Valid TXT extraction
- Empty document
- Unsupported file extension
- Malformed PDF
- Malformed DOCX
- Invalid UTF-8 text
- Whitespace-only text

All tests passed.

Note:
OCR for scanned PDFs is not implemented yet.

Status: Completed.

### Milestone 2.10: FastAPI Document Upload API

Installed python-multipart 0.0.34.

Created POST /documents/upload endpoint
in backend/app/api/routes.py.

Integrated FastAPI UploadFile with the
existing document extraction service.

Supported formats:
- PDF
- DOCX
- TXT

Implemented a maximum upload size of 10 MB.

Implemented HTTP error responses:
- 400: Empty document
- 413: File exceeds 10 MB
- 415: Unsupported file type
- 422: Invalid document

Verified successful uploads:
- TXT
- PDF
- DOCX

Verified error handling:
- Unsupported PNG
- Empty TXT
- Malformed PDF
- Oversized TXT

All upload tests passed.

Status: Completed.

### Milestone 2.11: Text Preprocessing and Chunking

Created:
- backend/app/services/text_processing_service.py
- backend/test_text_processing_service.py

Implemented the chunk_text() function.

Features:
- Configurable chunk size
- Configurable chunk overlap
- Whitespace normalization
- Empty input handling
- Chunk-size validation
- Overlap validation

Initial configuration:
- Chunk size: 1000 characters
- Chunk overlap: 150 characters

Tested nine scenarios:
- Empty input
- Short text
- Large text splitting
- Chunk overlap
- Custom chunk settings
- Whitespace normalization
- Invalid chunk size
- Invalid overlap
- Negative overlap

All nine tests passed.

Note:
Character-based chunking is currently implemented.
Token-based chunking is a future improvement.

Status: Completed.

### Milestone 2.12: Combined Document Processing Pipeline

Created:
- backend/app/services/processing_service.py
- backend/test_processing_service.py

Implemented process_document().

Combined the existing document extraction
and text chunking services.

Processing workflow:
1. Accept filename and file content.
2. Extract text using document_service.py.
3. Divide extracted text using text_processing_service.py.
4. Generate sequential chunk indexes.
5. Return structured processing results.

Returned information:
- Filename
- Extracted text
- Character count
- Chunk count
- Indexed text chunks

Tested the complete pipeline with:
- PDF
- DOCX
- TXT

Test results:
- PDF: 3,799 characters, 5 chunks
- DOCX: 3,799 characters, 5 chunks
- TXT: 3,799 characters, 5 chunks

All pipeline integration tests passed.

Status: Completed.

### Milestone 2.13: Integrated Document Processing API

Updated backend/app/api/routes.py to use
the combined process_document() service.

The document upload API now returns:
- Filename
- Extracted text
- Character count
- Chunk count
- Indexed text chunks

Updated text chunking to prefer word boundaries
while retaining overlapping context.

Documented expected HTTP error responses
in the FastAPI OpenAPI schema.

Verified PDF, DOCX, and TXT uploads through Swagger.

Verified chunking and processing tests:
- 10 chunking scenarios
- PDF processing
- DOCX processing
- TXT processing

All tests passed.

Status: Completed.


### Milestone 2.17: Persistent Document Storage

Integrated TiDB Cloud with the FastAPI backend.

Created:
- backend/app/models/document.py
- backend/app/services/database_service.py

Updated:
- backend/app/core/database.py
- backend/app/api/routes.py

Implemented SQLAlchemy ORM models:
- Document
- DocumentChunk

Implemented database session management
using SessionLocal and get_db().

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

All five API integration tests passed.

Security note:
Authentication and document ownership enforcement
must be implemented before public deployment.

Status: Completed.

### Milestone 2.18: Authentication and Document Ownership

Integrated Clerk authentication with FastAPI.

Configured:
- Clerk Secret Key
- Clerk JWT verification through remote JWKS
- Authorized frontend origins

Created:
- backend/app/core/auth.py
- backend/test_document_ownership.py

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

Tested nine ownership scenarios using
simulated authenticated identities.

All nine ownership tests passed.

Note:
Real two-account integration testing remains pending.
Authentication and ownership must be verified
before public deployment.

Status: Backend implementation completed.