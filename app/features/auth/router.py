from fastapi import (APIRouter, Depends, Request, Response, status,)
from app.features.auth.dependencies import get_auth_service, get_current_user
from app.features.auth.schema import (
    ChangePasswordRequest,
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

@router.post("/login/password")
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

@router.post("/login/otp/verify")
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
    current_user: User = Depends(get_current_user),
    auth_service: AuthService = Depends(get_auth_service),
):
    return auth_service.change_password(current_user, data, request)


# Refresh Token
# ==========================================================

@router.post("/refresh")
def refresh(
    request: Request,
    response: Response,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.refresh_access_token(
        request=request,
        response=response,
    )


# Logout
# ==========================================================

@router.post("/logout")
def logout(
    request: Request,
    response: Response,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.logout(
        request=request,
        response=response,
    )
