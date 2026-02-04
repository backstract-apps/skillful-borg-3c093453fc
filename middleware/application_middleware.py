"""
Auto-generated middleware file
Contains middleware functions and groups defined in the collection
"""

import os
from fastapi import Request, HTTPException, status
from starlette.middleware.base import BaseHTTPMiddleware
from typing import Callable, List, Dict, Any
import jwt
from clerk_backend_api import Clerk
from clerk_backend_api.security.types import AuthenticateRequestOptions
import httpx
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from textwrap import dedent


# Middleware: Auth Package Middleware
# Slug: auth_package_middleware
async def auth_package_middleware(request: Request) -> Dict[str, Any]:
    """
    Auth Package Middleware
    Generated from middleware ID: mid_7767af0d005e4fa49cc340e6e8b4f0f6
    """
    try:
        # Authorization:Bearer {{token}} = request.headers.get('Authorization')

        import logging
        import os
        import jwt
        from fastapi import HTTPException
        from sqlalchemy import text
        from database import SessionLocal

        # Configure logging
        logger = logging.getLogger(__name__)

        # Define public paths that don't require authentication
        public_paths = [
            "/mayson/auth/user/register",
            "/mayson/auth/user/login",
            "/docs",
            "/openapi.json",
            "/redoc",
            "/metrics",
            "/health",
            "/healthz",
            "/favicon.ico",
        ]

        # Get the request path
        request_path = request.url.path

        # Check if any public path is in the request path
        if any(public_path in request_path for public_path in public_paths):
            logger.debug(f"Skipping authentication for public path: {request_path}")
            return {}

        # Get configuration from environment variables
        auth_package_secret_key = dedent(
            """-----BEGIN PRIVATE KEY-----
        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
        ehrhhFd+zwUWTRIEPFbXJpBOffvMIrY=
        -----END PRIVATE KEY-----
        """
        ).strip()
        auth_package_encryption = os.getenv("AUTH_P_ENCRYPTION", "HS256")
        auth_package_existing_db = (
            os.getenv("AUTH_P_EXISTING_DB", "true").lower() == "true"
        )
        auth_package_table_name = os.getenv("AUTH_P_TABLE_NAME", "mayson_platform_auth")
        auth_package_identity_key = os.getenv("AUTH_P_IDENTITY_KEY", "email")

        # Extract JWT token from Authorization header
        auth_header = request.headers.get("Authorization") or request.headers.get(
            "authorization"
        )

        if not auth_header:
            logger.warning(f"No Authorization header found for {request.url.path}")
            raise HTTPException(status_code=401, detail="Authorization header missing")

        # Extract token from "Bearer <token>" format
        token = None
        if auth_header.startswith("Bearer ") or auth_header.startswith("bearer "):
            token = auth_header[7:]
        else:
            token = auth_header

        try:
            # Decode and verify JWT token
            decoded_token = jwt.decode(
                token, auth_package_secret_key, algorithms=[auth_package_encryption]
            )

            logger.debug(
                f"JWT decoded successfully. Token contains: {list(decoded_token.keys())}"
            )

            # Extract user data from the 'data' field (as per your login service structure)
            if "data" not in decoded_token:
                raise HTTPException(
                    status_code=401,
                    detail="Invalid token structure: 'data' field not found",
                )

            user_data = decoded_token["data"]

            # Validate against database if enabled
            if auth_package_existing_db:
                if auth_package_identity_key not in user_data:
                    raise HTTPException(
                        status_code=401,
                        detail=f"Invalid token: required field '{auth_package_identity_key}' not found in token data",
                    )

                token_value = user_data[auth_package_identity_key]

                # Validate user exists in database
                db = SessionLocal()
                try:
                    query = text(
                        f"SELECT COUNT(*) FROM {auth_package_table_name} WHERE {auth_package_identity_key} = :value"
                    )
                    result = db.execute(query, {"value": token_value})
                    count = result.scalar()

                    if count == 0:
                        logger.warning(f"User {token_value} not found in database")
                        raise HTTPException(
                            status_code=401,
                            detail="Invalid token: user not found or inactive",
                        )

                    logger.debug(f"User {token_value} validated successfully")
                except Exception as e:
                    logger.error(f"Database validation error: {str(e)}")
                    raise HTTPException(
                        status_code=500,
                        detail="Error validating token against database",
                    )
                finally:
                    db.close()

            # Store decoded token in request state for use in route handlers
            request.state.decoded_token = decoded_token
            request.state.token_user_data = user_data
            request.state.token_user = user_data.get(auth_package_identity_key)

            logger.debug(
                f"Token validated successfully for user: {user_data.get(auth_package_identity_key)}"
            )

            return {"user_data": user_data, "decoded_token": decoded_token}

        except jwt.ExpiredSignatureError:
            logger.warning(f"JWT token has expired for {request.url.path}")
            raise HTTPException(status_code=401, detail="Token has expired")
        except jwt.InvalidTokenError as e:
            logger.warning(f"Invalid JWT token for {request.url.path}: {str(e)}")
            raise HTTPException(status_code=401, detail="Invalid token")
        except HTTPException:
            raise
        except Exception as e:
            logger.error(f"Token validation error: {str(e)}", exc_info=True)
            raise HTTPException(
                status_code=500, detail="Internal server error during authentication"
            )

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware: CORS Middleware
# Slug: cors_middleware
async def cors_middleware(request: Request) -> Dict[str, Any]:
    """
    CORS Middleware
    Generated from middleware ID: mid_010930d3bab745a68bee957d04501dd2
    """
    try:

        def setup_cors_middleware(app: FastAPI):
            """
            Setup CORS middleware with configuration from environment variables
            """

            # Get CORS configuration from environment variables
            origins = os.getenv("CORS_ORIGIN", "*").split(",")
            methods = os.getenv("CORS_METHOD", "GET,POST,PUT,DELETE,OPTIONS").split(",")
            allowed_headers = os.getenv("CORS_HEADERS", "*").split(",")
            exposed_headers = (
                os.getenv("CORS_EXPOSED_HEADERS", "").split(",")
                if os.getenv("CORS_EXPOSED_HEADERS")
                else []
            )
            credentials = os.getenv("CORS_CREDENTIALS", "false").lower() == "true"
            max_age = int(os.getenv("CORS_MAX_AGE", "3600"))

            # Add CORS middleware
            app.add_middleware(
                CORSMiddleware,
                allow_origins=origins,
                allow_credentials=credentials,
                allow_methods=methods,
                allow_headers=allowed_headers,
                expose_headers=exposed_headers,
                max_age=max_age,
            )

            return app

        return {}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Middleware error: {str(e)}")


# Middleware Group Dependency Functions


async def platform_auth_authentication_middleware_group_dependency(
    request: Request,
) -> Dict[str, Any]:
    """
    Dependency function for middleware group: platform_auth_authentication_middleware_group
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute auth_package_middleware
    middleware_result = await auth_package_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result


async def default_dependency(request: Request) -> Dict[str, Any]:
    """
    Dependency function for middleware group: default
    Executes all middlewares in the group in sequence
    """
    result = {}

    # Execute cors_middleware
    middleware_result = await cors_middleware(request)
    if isinstance(middleware_result, dict):
        result.update(middleware_result)
        # Store middleware variables in request.state for API handlers to access
        for key, value in middleware_result.items():
            setattr(request.state, key, value)

    return result
