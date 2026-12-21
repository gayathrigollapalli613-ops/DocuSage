function formatFileSize(bytes = 0) {
  if (bytes < 1024) {
    return `${bytes} B`;
  }

  if (bytes < 1024 * 1024) {
    return `${(bytes / 1024).toFixed(1)} KB`;
  }

  return `${(bytes / (1024 * 1024)).toFixed(2)} MB`;
}


function DocumentCard({ document, onOpen, onDelete }) {
  const fileType = document.file_type?.toUpperCase() || "FILE";

  const formattedDate = document.created_at
    ? new Date(document.created_at).toLocaleDateString()
    : "Recently uploaded";

  return (
    <article className="document-card">
      <div className="document-card-top">
        <div className="file-icon">▤</div>
        <span className="file-type">{fileType}</span>
      </div>

      <h3 title={document.filename}>{document.filename}</h3>

      <div className="document-meta">
        <span>{formatFileSize(document.file_size_bytes)}</span>
        <span>{formattedDate}</span>
      </div>

      <div className="document-stats">
        <span>{document.character_count} characters</span>
        <span>{document.chunk_count} chunks</span>
      </div>

      <div className="document-actions">
        <button
          className="small-primary-button"
          onClick={() => onOpen(document.id)}
        >
          View
        </button>

        <button
          className="small-danger-button"
          onClick={() => onDelete(document.id)}
        >
          Delete
        </button>
      </div>
    </article>
  );
}

export default DocumentCard;