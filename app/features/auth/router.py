from typing import Annotated

from fastapi import (APIRouter, Depends, Header, Request, Response, status,)
from app.features.auth.dependencies import get_auth_service, get_current_user
from app.features.auth.schema import (
    ChangePasswordRequest,
    LoginResponse,
    LoginWithOtpRequest,
    LoginWithPasswordRequest,
    RegisterRequest,
    SendOtpRequest,
)
from app.features.auth.service import AuthService
from app.features.users.models import User
from app.features.users.schema import UserResponse


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)

CsrfTokenHeader = Annotated[
    str | None,
    Header(
        alias="X-CSRF-Token",
        description=(
            "Value returned in the X-CSRF-Token response header after login. "
            "It must match the csrf_token cookie."
        ),
    ),
]


# Register
# ==========================================================

@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
    response_model=UserResponse,
)
def register(
    data: RegisterRequest,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.register(data)


# Login Password
# ==========================================================

@router.post(
    "/login/password",
    response_model=LoginResponse,
)
def login_with_password(
    data: LoginWithPasswordRequest,
    response: Response,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.login_with_password(
        data=data,
        response=response,
    )


# Request OTP
# ==========================================================

@router.post("/login/otp/request")
def request_otp(
    data: SendOtpRequest,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.request_login_otp(data)


# Verify OTP
# ==========================================================

@router.post(
    "/login/otp/verify",
    response_model=LoginResponse,
)
def verify_otp(
    data: LoginWithOtpRequest,
    response: Response,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.verify_login_otp(
        data=data,
        response=response,
    )


# Change Password
# ==========================================================

@router.post("/change-password")
def change_password(
    data: ChangePasswordRequest,
    request: Request,
    csrf_token: CsrfTokenHeader = None,
    current_user: User = Depends(get_current_user),
    auth_service: AuthService = Depends(get_auth_service),
):
    return auth_service.change_password(
        user=current_user,
        data=data,
        request=request,
        csrf_token=csrf_token,
    )


# Logout
# ==========================================================

@router.post("/logout")
def logout(
    request: Request,
    response: Response,
    csrf_token: CsrfTokenHeader = None,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.logout(
        request=request,
        response=response,
        csrf_token=csrf_token,
    )
