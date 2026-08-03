from fastapi import (APIRouter,Depends,Response,status,)
from app.features.auth.dependencies import get_auth_service
from app.features.auth.schema import (RegisterRequest,LoginPasswordRequest,LoginOtpRequest,VerifyOtpRequest,ForgotPasswordRequest,ResetPasswordRequest,)
from app.features.auth.service import AuthService


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"],
)


# Register
# ==========================================================

@router.post(
    "/register",
    status_code=status.HTTP_201_CREATED,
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
    data: LoginPasswordRequest,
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
    data: LoginOtpRequest,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.request_login_otp(data)


# Verify OTP
# ==========================================================

@router.post("/login/otp/verify")
def verify_otp(
    data: VerifyOtpRequest,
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
    response: Response,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.refresh_access_token(response)


# Logout
# ==========================================================

@router.post("/logout")
def logout(
    response: Response,
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.logout(response)


# Current User
# ==========================================================

@router.get("/me")
def me(
    auth_service: AuthService = Depends(get_auth_service),
):

    return auth_service.me()