from fastapi import (APIRouter, Depends, Request, Response, status,)
from app.features.auth.dependencies import get_auth_service
from app.features.auth.schema import (
    ForgotPasswordRequest,
    LoginWithOtpRequest,
    LoginWithPasswordRequest,
    RegisterRequest,
    ResetPasswordRequest,
    SendOtpRequest,
)
from app.features.auth.service import AuthService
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


# Forgot Password
# ==========================================================

@router.post("/forgot-password")
def forgot_password(
    data: ForgotPasswordRequest,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.forgot_password(data)


# Reset Password
# ==========================================================

@router.post("/reset-password")
def reset_password(
    data: ResetPasswordRequest,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.reset_password(data)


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
