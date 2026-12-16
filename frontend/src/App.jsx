import { useState } from "react";

import {
  SignInButton,
  SignUpButton,
  UserButton,
  useAuth,
  useUser
} from "@clerk/react";


const API_BASE_URL =
  import.meta.env.VITE_API_BASE_URL ||
  "http://127.0.0.1:8000";


function App() {

  const { isLoaded, isSignedIn, getToken } = useAuth();

  const { user } = useUser();

  const [apiResult, setApiResult] = useState(null);

  const [loading, setLoading] = useState(false);


  // Test authentication with our FastAPI backend
  const testBackendAuthentication = async () => {

    setLoading(true);
    setApiResult(null);

    try {

      // Get the current Clerk session token
      const token = await getToken();

      if (!token) {
        throw new Error("No active session token found.");
      }

      // Send the token to FastAPI
      const response = await fetch(
        `${API_BASE_URL}/auth/me`,
        {
          method: "GET",
          headers: {
            Authorization: `Bearer ${token}`
          }
        }
      );

      const result = await response.json();

      setApiResult({
        status: response.status,
        data: result
      });

    } catch (error) {

      setApiResult({
        status: "Error",
        data: {
          detail: error.message
        }
      });

    } finally {
      setLoading(false);
    }
  };


  if (!isLoaded) {
    return <p>Loading DocuSage...</p>;
  }


  return (
    <div className="app-container">

      <header className="navbar">

        <h2>DocuSage</h2>

        <div className="auth-controls">

          {isSignedIn ? (

            <>
              <span>
                Welcome, {user?.firstName || "User"}
              </span>

              <UserButton />
            </>

          ) : (

            <>
              <SignInButton>
                <button className="secondary-button">
                  Sign In
                </button>
              </SignInButton>

              <SignUpButton>
                <button className="primary-button">
                  Create Account
                </button>
              </SignUpButton>
            </>

          )}

        </div>

      </header>


      <main className="main-content">

        <h1>AI-Powered Research & Knowledge Assistant</h1>

        <p>
          Upload your documents, explore their contents,
          and get intelligent answers with DocuSage.
        </p>


        {isSignedIn ? (

          <section className="dashboard-card">

            <h2>Authentication Successful!</h2>

            <p>
              You are signed in to DocuSage.
            </p>

            <p>
              Clerk User ID: {user?.id}
            </p>

            <button
              className="primary-button"
              onClick={testBackendAuthentication}
              disabled={loading}
            >
              {loading
                ? "Verifying..."
                : "Test Backend Authentication"}
            </button>

            {apiResult && (

              <div className="result-panel">

                <h3>FastAPI Response</h3>

                <p>
                  HTTP Status: {apiResult.status}
                </p>

                <pre>
                  {JSON.stringify(
                    apiResult.data,
                    null,
                    2
                  )}
                </pre>

              </div>

            )}

          </section>

        ) : (

          <section className="welcome-card">

            <h2>Welcome to DocuSage</h2>

            <p>
              Create an account or sign in to continue.
            </p>

            <SignUpButton>
              <button className="primary-button">
                Get Started
              </button>
            </SignUpButton>

          </section>

        )}

      </main>

    </div>
  );
}


export default App;