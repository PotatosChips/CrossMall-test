"""管理员模块测试 — 对应 AdminController。"""

import pytest

from utils.assertions import assert_result_list, assert_status, assert_success

pytestmark = [pytest.mark.admin]


def test_list_users(admin_api):
    body = assert_success(admin_api.list_users())
    users = assert_result_list(body)
    assert len(users) > 0
    assert "username" in users[0]
    assert "role" in users[0]


def test_buyer_cannot_list_users(buyer_client):
    response = buyer_client.get("/admin/users")
    assert response.status_code == 403


def test_cannot_disable_admin(admin_api):
    """不能禁用管理员账号自身。"""
    users = assert_success(admin_api.list_users())["list"]
    admin_user = next(u for u in users if u["username"] == "admin")
    response = admin_api.update_user_status(admin_user["id"], status=0)
    assert_status(response, 200)
    assert response.json()["success"] is False
