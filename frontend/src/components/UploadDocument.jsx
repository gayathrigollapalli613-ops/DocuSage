import { useRef, useState } from "react";


function UploadDocument({ onUpload, uploading }) {
  const [selectedFile, setSelectedFile] = useState(null);
  const [validationError, setValidationError] = useState("");

  const inputRef = useRef(null);

  const handleFileChange = (event) => {
    const file = event.target.files?.[0];

    setValidationError("");
    setSelectedFile(null);

    if (!file) {
      return;
    }

    const allowedExtensions = [".pdf", ".docx", ".txt"];

    const extension = file.name
      .slice(file.name.lastIndexOf("."))
      .toLowerCase();

    if (!allowedExtensions.includes(extension)) {
      setValidationError("Only PDF, DOCX and TXT files are supported.");
      return;
    }

    if (file.size > 10 * 1024 * 1024) {
      setValidationError("File size must not exceed 10 MB.");
      return;
    }

    if (file.size === 0) {
      setValidationError("Please select a non-empty document.");
      return;
    }

    setSelectedFile(file);
  };


  const handleSubmit = async (event) => {
    event.preventDefault();

    if (!selectedFile || uploading) {
      return;
    }

    try {
      await onUpload(selectedFile);

      setSelectedFile(null);

      if (inputRef.current) {
        inputRef.current.value = "";
      }
    } catch {
      // Dashboard displays the actual API error.
    }
  };


  return (
    <section className="upload-section">

      <div className="upload-heading">
        <div>
          <h2>Upload a document</h2>
          <p>Add documents to your personal research library.</p>
        </div>
        <span className="upload-symbol">↑</span>
      </div>

      <form onSubmit={handleSubmit}>

        <label className="file-picker">
          <input
            ref={inputRef}
            type="file"
            accept=".pdf,.docx,.txt"
            onChange={handleFileChange}
            disabled={uploading}
          />

          <span className="file-picker-icon">＋</span>

          <strong>
            {selectedFile
              ? selectedFile.name
              : "Choose a document to upload"}
          </strong>

          <span>
            PDF, DOCX or TXT · Maximum size 10 MB
          </span>
        </label>

        {validationError && (
          <p className="validation-error">{validationError}</p>
        )}

        <button
          type="submit"
          className="primary-button upload-button"
          disabled={!selectedFile || uploading}
        >
          {uploading ? "Processing document..." : "Upload document"}
        </button>

      </form>
    </section>
  );
}

export default UploadDocument;