import { useCallback, useEffect, useState } from "react";
import { useAuth } from "@clerk/react";

import Navbar from "../components/Navbar";
import Sidebar from "../components/Sidebar";
import DocumentCard from "../components/DocumentCard";
import UploadDocument from "../components/UploadDocument";

import {
  getDocuments,
  uploadDocument,
  getDocument,
  deleteDocument,
} from "../services/api";


function Dashboard() {
  const { getToken } = useAuth();

  const [documents, setDocuments] = useState([]);
  const [selectedDocument, setSelectedDocument] = useState(null);

  const [activeView, setActiveView] = useState("overview");

  const [loading, setLoading] = useState(true);
  const [uploading, setUploading] = useState(false);

  const [error, setError] = useState("");
  const [message, setMessage] = useState("");


  // Load documents belonging to the authenticated user
  const loadDocuments = useCallback(async () => {
    setLoading(true);
    setError("");

    try {
      const response = await getDocuments(getToken);
      setDocuments(response.items || []);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }, [getToken]);


  // Load documents when the dashboard opens
  useEffect(() => {
    const timer = setTimeout(() => {
        loadDocuments();
    }, 0);

    return () => clearTimeout(timer);
  }, [loadDocuments]);
  

  // Upload a new document
  const handleUpload = async (file) => {
    setUploading(true);
    setError("");
    setMessage("");

    try {
      const response = await uploadDocument(file, getToken);

      setMessage(
        `${response.filename} uploaded successfully.`
      );

      await loadDocuments();

    } catch (err) {
      setError(err.message);
      throw err;
    } finally {
      setUploading(false);
    }
  };


  // Retrieve document details and chunks
  const handleOpenDocument = async (documentId) => {
    setError("");
    setSelectedDocument(null);
    setLoading(true);

    try {
      const response = await getDocument(documentId, getToken);
      setSelectedDocument(response);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };


  // Delete a document
  const handleDeleteDocument = async (documentId) => {
    const confirmed = window.confirm(
      "Are you sure you want to delete this document?"
    );

    if (!confirmed) {
      return;
    }

    setError("");
    setMessage("");

    try {
      await deleteDocument(documentId, getToken);

      setMessage("Document deleted successfully.");

      if (selectedDocument?.id === documentId) {
        setSelectedDocument(null);
      }

      await loadDocuments();

    } catch (err) {
      setError(err.message);
    }
  };


  const totalChunks = documents.reduce(
    (total, document) => total + document.chunk_count,
    0
  );


  const displayedDocuments =
    activeView === "overview"
      ? documents.slice(0, 4)
      : documents;


  return (
    <div className="dashboard-container">

      <Navbar />

      <div className="dashboard-layout">

        <Sidebar
          activeView={activeView}
          onViewChange={(view) => {
            setActiveView(view);
            setSelectedDocument(null);
          }}
        />

        <main className="dashboard-main">

          {selectedDocument ? (

            <section className="document-detail-view">

              <button
                className="back-button"
                onClick={() => setSelectedDocument(null)}
              >
                ← Back to documents
              </button>

              <h1>{selectedDocument.filename}</h1>

              <div className="detail-stats">
                <span>
                  {selectedDocument.character_count} characters
                </span>

                <span>
                  {selectedDocument.chunk_count} chunks
                </span>
              </div>

              <section className="detail-panel">
                <h2>Extracted text</h2>

                <pre className="extracted-text">
                  {selectedDocument.extracted_text || "No text available."}
                </pre>
              </section>

              <section className="detail-panel">
                <h2>Document chunks</h2>

                {selectedDocument.chunks?.length > 0 ? (
                    selectedDocument.chunks.map((chunk) => (
                        <article
                            className="chunk-card"
                            key={chunk.chunk_index}
                        >
                            <strong>Chunk {chunk.chunk_index}</strong>
                            <p>{chunk.content}</p>
                        </article>
                    ))
                ) : (
                    <p>No chunks available for this document.</p>
                )}
              </section>

            </section>

          ) : (

            <>

              <div className="page-heading">
                <div>
                  <p className="eyebrow">YOUR WORKSPACE</p>

                  <h1>
                    {activeView === "overview"
                      ? "Dashboard"
                      : "My Documents"}
                  </h1>

                  <p>
                    Manage your documents and organize your research.
                  </p>
                </div>

                <span className="workspace-badge">
                  Personal workspace
                </span>
              </div>


              {error && (
                <div className="alert error-alert">
                  {error}
                </div>
              )}

              {message && (
                <div className="alert success-alert">
                  {message}
                </div>
              )}


              {activeView === "overview" && (

                <>

                  <div className="stats-grid">

                    <div className="stat-card">
                      <span>Total documents</span>
                      <strong>{documents.length}</strong>
                    </div>

                    <div className="stat-card">
                      <span>Total chunks</span>
                      <strong>{totalChunks}</strong>
                    </div>

                  </div>


                  <UploadDocument
                    onUpload={handleUpload}
                    uploading={uploading}
                  />

                </>

              )}


              <section className="documents-section">

                <div className="section-heading">
                  <div>
                    <h2>
                      {activeView === "overview"
                        ? "Recent documents"
                        : "Your document library"}
                    </h2>

                    <p>
                      {documents.length} document(s) in your library
                    </p>
                  </div>

                  {activeView === "overview" && documents.length > 4 && (
                    <button
                      className="text-button"
                      onClick={() => setActiveView("documents")}
                    >
                      View all →
                    </button>
                  )}

                </div>


                {loading ? (

                  <div className="empty-state">
                    Loading your documents...
                  </div>

                ) : displayedDocuments.length === 0 ? (

                  <div className="empty-state">
                    <span className="empty-icon">▤</span>

                    <h3>No documents yet</h3>

                    <p>
                      Upload your first document to start your research library.
                    </p>
                  </div>

                ) : (

                  <div className="document-grid">

                    {displayedDocuments.map((document) => (

                      <DocumentCard
                        key={document.id}
                        document={document}
                        onOpen={handleOpenDocument}
                        onDelete={handleDeleteDocument}
                      />

                    ))}

                  </div>

                )}

              </section>

            </>

          )}

        </main>

      </div>

    </div>
  );
}

export default Dashboard;