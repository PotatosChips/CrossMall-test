"""商品分类模块测试 — 对应 CategoryController / AdminController。"""

import pytest

from utils.assertions import assert_result_list, assert_status, assert_success

pytestmark = [pytest.mark.category]


def test_list_categories_returns_200(category_api):
    response = category_api.list_categories()
    assert_status(response, 200)


def test_list_categories_success(category_api):
    body = assert_success(category_api.list_categories())
    categories = assert_result_list(body)
    assert len(categories) > 0
    assert "id" in categories[0]
    assert "categoryName" in categories[0]


def test_list_categories_has_total(category_api):
    body = assert_success(category_api.list_categories())
    assert "total" in body
    assert body["total"] >= len(body["list"])


@pytest.mark.admin
def test_admin_create_and_delete_category(admin_category):
    """新增分类后立即删除，避免污染数据库。"""
    name = "自动化测试分类"
    create_resp = admin_category.create_category(name, sort=99)
    assert_success(create_resp)

    body = assert_success(admin_category.list_categories())
    created = [c for c in body["list"] if c["categoryName"] == name]
    assert len(created) == 1

    delete_resp = admin_category.delete_category(created[0]["id"])
    assert_success(delete_resp)


@pytest.mark.admin
def test_buyer_cannot_create_category(buyer_client):
    """买家无权限访问管理员接口，应返回 403。"""
    response = buyer_client.post("/admin/categories", params={"categoryName": "非法", "sort": 1})
    assert response.status_code == 403
