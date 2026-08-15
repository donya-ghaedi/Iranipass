from http.cookies import SimpleCookie

import pytest
from fastapi import HTTPException, Response
from starlette.requests import Request

from app.features.auth.service import AuthService
from main import app


def make_request(cookie_header: str = "") -> Request:
    headers = []
    if cookie_header:
        headers.append((b"cookie", cookie_header.encode("ascii")))
    return Request({"type": "http", "headers": headers})


def test_csrf_validation_accepts_matching_cookie_and_header():
    request = make_request("csrf_token=test-token")

    AuthService._validate_csrf(request, "test-token")


@pytest.mark.parametrize("header_token", [None, "", "different-token"])
def test_csrf_validation_rejects_missing_or_mismatched_header(header_token):
    request = make_request("csrf_token=test-token")

    with pytest.raises(HTTPException) as exc_info:
        AuthService._validate_csrf(request, header_token)

    assert exc_info.value.status_code == 403
    assert exc_info.value.detail == "CSRF validation failed."


def test_auth_cookies_expose_the_matching_csrf_response_header():
    response = Response()

    AuthService._set_auth_cookies(
        response=response,
        access_token="access-token",
    )

    csrf_header = response.headers["X-CSRF-Token"]
    cookies = SimpleCookie()
    for set_cookie in response.headers.getlist("set-cookie"):
        cookies.load(set_cookie)

    assert cookies["csrf_token"].value == csrf_header
    assert "refresh_token" not in cookies


def test_refresh_endpoint_is_not_exposed():
    assert "/auth/refresh" not in app.openapi()["paths"]


@pytest.mark.parametrize(
    "path",
    ["/auth/login/password", "/auth/login/otp/verify"],
)
def test_login_endpoints_document_the_login_response(path):
    response_schema = app.openapi()["paths"][path]["post"]["responses"]["200"][
        "content"
    ]["application/json"]["schema"]

    assert response_schema == {
        "$ref": "#/components/schemas/LoginResponse",
    }
