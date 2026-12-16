from clerk_backend_api import (
    AuthenticateRequestOptions,
    authenticate_request
)
from clerk_backend_api.security.types import RequestState

from fastapi import Depends, HTTPException, Request
from fastapi.security import (
    HTTPBearer,
    HTTPAuthorizationCredentials
)

from app.core.config import settings


# Configure HTTP Bearer authentication
http_bearer = HTTPBearer(auto_error=False)


def require_auth(
    request: Request,
    credentials: HTTPAuthorizationCredentials | None = Depends(http_bearer)
) -> RequestState:
    """
    Verify the Clerk session token and authenticate the user.
    """

    # Check clerk secret configuration
    if not settings.CLERK_SECRET_KEY:
        raise HTTPException(
            status_code=503,
            detail="Clerk secret key is not configured."
        )

    if not settings.CLERK_AUTHORIZED_PARTIES:
        raise HTTPException(
            status_code=503,
            detail="Authorized frontend origins are not configured."
        )

    # Verify the incoming session token
    state = authenticate_request(
        request,
        AuthenticateRequestOptions(
            secret_key=settings.CLERK_SECRET_KEY,
            jwt_key=None,
            authorized_parties=settings.CLERK_AUTHORIZED_PARTIES,
            accepts_token=["session_token"]
        )
    )

    # Reject unauthenticated requests
    if not state.is_signed_in:
        reason = (
            state.reason.name
            if state.reason
            else "Unauthorized"
        )

        raise HTTPException(
            status_code=401,
            detail=reason,
            headers={"WWW-Authenticate": "Bearer"}
        )

    return state


def get_current_user(
    state: RequestState = Depends(require_auth)
) -> str:
    """
    Retrieve the authenticated Clerk user ID.
    """

    user_id = state.payload.get("sub")

    if not user_id:
        raise HTTPException(
            status_code=401,
            detail="Authenticated user ID is missing."
        )

    return user_id