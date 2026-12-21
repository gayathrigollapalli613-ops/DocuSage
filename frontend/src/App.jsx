import { useAuth, SignInButton, SignUpButton } from "@clerk/react";

import Dashboard from "./pages/Dashboard";

import "./App.css";


function App() {
  const { isLoaded, isSignedIn } = useAuth();

  if (!isLoaded) {
    return (
      <div className="loading-screen">
        Loading DocuSage...
      </div>
    );
  }

  if (!isSignedIn) {
    return (
      <div className="auth-page">

        <div className="auth-card">

          <div className="brand auth-brand">
            <div className="brand-icon">D</div>
            <span>DocuSage</span>
          </div>

          <h1>Your personal research assistant</h1>

          <p>
            Upload your documents, explore your knowledge,
            and get intelligent answers with DocuSage.
          </p>

          <div className="auth-buttons">

            <SignInButton>
              <button className="primary-button">
                Sign In
              </button>
            </SignInButton>

            <SignUpButton>
              <button className="outline-button">
                Create an account
              </button>
            </SignUpButton>

          </div>

        </div>

      </div>
    );
  }

  return <Dashboard />;
}

export default App;