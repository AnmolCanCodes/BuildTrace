from typing import Any

from fastapi import FastAPI, Request, status
from fastapi.responses import JSONResponse

from app.core.logging import get_logger

logger = get_logger(__name__)


class BuildTraceException(Exception):
    """Base exception for all application-specific errors."""

    def __init__(
        self,
        message: str,
        *,
        code: str = "BUILDTRACE_ERROR",
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        details: dict[str, Any] | None = None,
    ) -> None:
        self.message = message
        self.code = code
        self.status_code = status_code
        self.details = details or {}

        super().__init__(message)


class ResourceNotFoundError(BuildTraceException):
    """Raised when a requested resource does not exist."""

    def __init__(
        self,
        message: str = "Resource not found.",
        *,
        code: str = "RESOURCE_NOT_FOUND",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status.HTTP_404_NOT_FOUND,
            details=details,
        )


class AuthenticationError(BuildTraceException):
    """Raised when authentication fails."""

    def __init__(
        self,
        message: str = "Authentication required.",
        *,
        code: str = "AUTHENTICATION_FAILED",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status.HTTP_401_UNAUTHORIZED,
            details=details,
        )


class AuthorizationError(BuildTraceException):
    """Raised when a user lacks permission to access a resource."""

    def __init__(
        self,
        message: str = "You do not have permission to perform this action.",
        *,
        code: str = "PERMISSION_DENIED",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status.HTTP_403_FORBIDDEN,
            details=details,
        )


class ValidationError(BuildTraceException):
    """Raised when application-level business validation fails."""

    def __init__(
        self,
        message: str = "The supplied data is invalid.",
        *,
        code: str = "VALIDATION_ERROR",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            details=details,
        )


class ExternalServiceError(BuildTraceException):
    """Raised when an external integration fails."""

    def __init__(
        self,
        message: str = "An external service request failed.",
        *,
        code: str = "EXTERNAL_SERVICE_ERROR",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status.HTTP_502_BAD_GATEWAY,
            details=details,
        )


class GitHubIntegrationError(ExternalServiceError):
    """Raised when a GitHub integration operation fails."""

    def __init__(
        self,
        message: str = "GitHub integration failed.",
        *,
        code: str = "GITHUB_INTEGRATION_ERROR",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            details=details,
        )


class InvestigationError(BuildTraceException):
    """Raised when an investigation cannot be completed."""

    def __init__(
        self,
        message: str = "Investigation failed.",
        *,
        code: str = "INVESTIGATION_ERROR",
        details: dict[str, Any] | None = None,
    ) -> None:
        super().__init__(
            message,
            code=code,
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            details=details,
        )


async def buildtrace_exception_handler(
    request: Request,
    exc: BuildTraceException,
) -> JSONResponse:
    """Convert application exceptions into consistent API responses."""

    if exc.status_code >= 500:
        logger.error(
            "application_error",
            error_code=exc.code,
            path=request.url.path,
            method=request.method,
        )
    else:
        logger.warning(
            "application_request_error",
            error_code=exc.code,
            path=request.url.path,
            method=request.method,
        )

    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": {
                "code": exc.code,
                "message": exc.message,
                "details": exc.details,
            }
        },
    )


async def unexpected_exception_handler(
    request: Request,
    exc: Exception,
) -> JSONResponse:
    """Handle unexpected exceptions without exposing internal details."""

    logger.exception(
        "unhandled_exception",
        path=request.url.path,
        method=request.method,
    )

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": {
                "code": "INTERNAL_SERVER_ERROR",
                "message": "An unexpected error occurred.",
                "details": {},
            }
        },
    )


def register_exception_handlers(app: FastAPI) -> None:
    """Register application-wide exception handlers."""

    app.add_exception_handler(
        BuildTraceException,
        buildtrace_exception_handler,
    )

    app.add_exception_handler(
        Exception,
        unexpected_exception_handler,
    )