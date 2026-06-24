"""购物车模块测试 — 对应 CartController。"""

import pytest

from utils.helpers import get_product_with_stock
from utils.assertions import assert_result_data, assert_status, assert_success

pytestmark = [pytest.mark.cart]


@pytest.mark.smoke
def test_add_to_cart(buyer_cart, product_api):
    product = get_product_with_stock(product_api)
    product_id = product["id"]
    body = assert_success(buyer_cart.add_item(product_id, quantity=1))
    data = assert_result_data(body)
    assert data["productId"] == product_id
    assert data["quantity"] == 1


def test_list_cart(buyer_cart, product_api):
    product_id = get_product_with_stock(product_api)["id"]
    buyer_cart.add_item(product_id, quantity=2)
    body = assert_success(buyer_cart.list_items())
    assert len(body["list"]) >= 1


def test_update_cart_quantity(buyer_cart, product_api):
    product_id = get_product_with_stock(product_api)["id"]
    add_body = assert_success(buyer_cart.add_item(product_id, quantity=1))
    cart_id = add_body["data"]["id"]
    assert_success(buyer_cart.update_quantity(cart_id, quantity=3))


def test_delete_cart_item(buyer_cart, product_api):
    product_id = get_product_with_stock(product_api)["id"]
    add_body = assert_success(buyer_cart.add_item(product_id, quantity=1))
    cart_id = add_body["data"]["id"]
    assert_success(buyer_cart.delete_item(cart_id))


def test_cart_requires_auth(anonymous_client, product_api):
    product_id = get_product_with_stock(product_api)["id"]
    response = anonymous_client.post("/cart", params={"productId": product_id, "quantity": 1})
    assert_status(response, 401)
