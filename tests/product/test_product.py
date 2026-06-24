"""商品模块测试 — 对应 ProductController / SellerController。"""

import pytest

from utils.assertions import assert_result_data, assert_result_list, assert_status, assert_success

pytestmark = [pytest.mark.product]


@pytest.mark.smoke
def test_list_products(product_api):
    body = assert_success(product_api.list_products())
    products = assert_result_list(body)
    assert len(products) > 0
    assert "productName" in products[0]
    assert "price" in products[0]


def test_list_products_pagination(product_api):
    body = assert_success(product_api.list_products(page=1, page_size=2))
    assert len(body["list"]) <= 2


def test_list_products_sort_by_price(product_api):
    body = assert_success(product_api.list_products(sort="price_asc"))
    prices = [p["price"] for p in body["list"]]
    assert prices == sorted(prices)


def test_get_product_detail(product_api):
    list_body = assert_success(product_api.list_products(page_size=1))
    product_id = list_body["list"][0]["id"]
    detail_body = assert_success(product_api.get_product(product_id))
    data = assert_result_data(detail_body)
    assert data["id"] == product_id


def test_get_nonexistent_product(product_api):
    response = product_api.get_product(999999)
    assert_status(response, 200)
    body = response.json()
    assert body.get("success") is False or body.get("data") is None


@pytest.mark.seller
def test_seller_list_products(seller_api):
    body = assert_success(seller_api.list_products())
    assert_result_list(body)


@pytest.mark.seller
def test_seller_create_update_product(seller_api, category_api):
    """卖家上架商品后立即下架（status=0），避免污染数据。"""
    category_name = assert_success(category_api.list_categories())["list"][0]["categoryName"]
    create_resp = seller_api.create_product(
        product_name="自动化测试商品",
        category_name=category_name,
        price=99.9,
        stock=10,
        description="pytest 自动创建",
    )
    assert_success(create_resp)

    list_body = assert_success(seller_api.list_products(keyword="自动化测试商品"))
    product = list_body["list"][0]
    product_id = product["id"]

    update_resp = seller_api.update_product(
        product_id=product_id,
        product_name="自动化测试商品",
        category_name=category_name,
        price=99.9,
        stock=0,
        status=0,
    )
    assert_success(update_resp)


@pytest.mark.seller
def test_buyer_cannot_access_seller_api(buyer_client):
    response = buyer_client.get("/seller/products")
    assert response.status_code == 403
