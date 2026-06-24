"""用户认证模块测试 — 对应 ApiloginController。"""

import pytest

from utils.assertions import assert_fail, assert_has_token, assert_status, assert_success

pytestmark = [pytest.mark.auth]


@pytest.mark.smoke
def test_login_returns_200(auth_api):
    response = auth_api.login("buyer1", "123456")
    assert_status(response, 200)


@pytest.mark.smoke
def test_login_success_flag(auth_api):
    body = assert_success(auth_api.login("buyer1", "123456"))
    assert body["success"] is True


@pytest.mark.smoke
def test_login_returns_token(auth_api):
    body = assert_success(auth_api.login("buyer1", "123456"))
    assert_has_token(body)


@pytest.mark.smoke
def test_login_returns_username(auth_api):
    body = assert_success(auth_api.login("buyer1", "123456"))
    assert body["username"] == "buyer1"


@pytest.mark.smoke
def test_login_returns_role(auth_api):
    body = assert_success(auth_api.login("buyer1", "123456"))
    assert body["role"] == 0


@pytest.mark.smoke
def test_seller_login_has_merchant_id(auth_api):
    """卖家登录应额外返回 merchantId。"""
    body = assert_success(auth_api.login("seller_jp", "123456"))
    assert body["role"] == 1
    assert "merchantId" in body


@pytest.mark.parametrize(
    "username,password",
    [
        ("buyer1", "wrong_password"),
        ("wrong_user", "123456"),
        ("", "123456"),
        ("buyer1", ""),
    ],
    ids=["wrong_password", "wrong_username", "empty_username", "empty_password"],
)
def test_invalid_credentials_return_401(auth_api, username, password):
    response = auth_api.login(username, password)
    assert_status(response, 401)
    assert_fail(response)


def test_user_info_with_token(buyer_auth):
    body = assert_success(buyer_auth.user_info())
    assert body["username"] == "buyer1"


def test_user_info_without_token(auth_api):
    response = auth_api.user_info()
    assert_status(response, 401)


def test_logout_returns_success(buyer_auth):
    body = assert_success(buyer_auth.logout())
    assert body["success"] is True


def test_register_empty_username(auth_api):
    response = auth_api.register_buyer("", "123456")
    assert response.status_code == 400


def test_register_short_password(auth_api):
    response = auth_api.register_buyer("testuser_x", "123")
    assert response.status_code == 400
