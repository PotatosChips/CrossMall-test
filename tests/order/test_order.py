"""订单模块测试 — 对应 OrderController。"""

import pytest

from utils.helpers import get_product_with_stock
from utils.assertions import assert_result_data, assert_status, assert_success

pytestmark = [pytest.mark.order]


def test_create_and_pay_order(buyer_cart, buyer_order, product_api, default_order_data):
    """下单并支付。"""
    product_id = get_product_with_stock(product_api)["id"]
    buyer_cart.add_item(product_id, quantity=1)

    order_body = assert_success(buyer_order.create_order(**default_order_data))
    order = assert_result_data(order_body)
    assert order["status"] == 0
    assert_success(buyer_order.pay_order(order["orderNo"]))


@pytest.mark.smoke
@pytest.mark.slow
def test_full_order_lifecycle(buyer_cart, buyer_order, seller_order, product_api, default_order_data):
    """完整链路：加购 → 下单 → 支付 → 发货 → 确认收货（使用 seller_jp 的商品）。"""
    product_id = get_product_with_stock(product_api, merchant_id=1)["id"]
    buyer_cart.add_item(product_id, quantity=1)

    order_body = assert_success(buyer_order.create_order(**default_order_data))
    order_no = order_body["data"]["orderNo"]

    detail = assert_success(buyer_order.get_order(order_no))
    assert detail["data"]["orderNo"] == order_no

    assert_success(buyer_order.pay_order(order_no))
    assert_success(seller_order.ship_order(order_no, company="顺丰速运", content="已发货"))
    assert_success(buyer_order.confirm_order(order_no))


def test_list_buyer_orders(buyer_order):
    body = assert_success(buyer_order.list_orders())
    assert "list" in body


def test_list_seller_orders(seller_order):
    body = assert_success(seller_order.list_seller_orders())
    assert "list" in body


def test_create_order_without_auth(anonymous_client, default_order_data):
    """未登录访问订单接口应返回 401。"""
    params = {
        "payType": default_order_data["pay_type"],
        "address": default_order_data["address"],
        "receiverName": default_order_data["receiver_name"],
        "receiverPhone": default_order_data["receiver_phone"],
    }
    response = anonymous_client.post("/order", params=params)
    assert_status(response, 401)
