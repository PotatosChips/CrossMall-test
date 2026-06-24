"""售后模块测试 — 对应 AfterSaleController。"""

import pytest

from api.review_api import AfterSaleApi
from utils.assertions import assert_status, assert_success

pytestmark = [pytest.mark.after_sale]


def test_list_after_sales(after_sale_api):
    body = assert_success(after_sale_api.list_buyer())
    assert "list" in body


def test_apply_after_sale_invalid_order(after_sale_api):
    """无效订单号申请售后应失败。"""
    response = after_sale_api.apply(order_no="INVALID", sale_type=1, reason="测试")
    assert_status(response, 200)
    assert response.json()["success"] is False


def test_seller_list_after_sales(api_base_url, seller_token):
    api = AfterSaleApi(base_url=api_base_url, token=seller_token)
    body = assert_success(api.list_seller())
    assert "list" in body


def test_after_sale_requires_auth(anonymous_client):
    response = anonymous_client.get("/after-sales")
    assert_status(response, 401)
