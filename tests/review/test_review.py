"""评价模块测试 — 对应 ReviewController。"""

import pytest

from api.review_api import ReviewApi
from utils.assertions import assert_status, assert_success

pytestmark = [pytest.mark.review]


def test_list_reviews_by_product(product_api, api_base_url):
    """按商品 ID 查评价（公开接口，无需登录）。"""
    product_id = assert_success(product_api.list_products(page_size=1))["list"][0]["id"]
    api = ReviewApi(base_url=api_base_url)
    body = assert_success(api.list_by_product(product_id))
    assert isinstance(body["list"], list)


def test_create_review_without_completed_order(review_api):
    """未完成订单不能评价，应返回失败。"""
    response = review_api.create_review(
        order_no="FAKE_ORDER_NO",
        product_id=1,
        score=5,
        content="测试评价",
    )
    assert_status(response, 200)
    assert response.json()["success"] is False
