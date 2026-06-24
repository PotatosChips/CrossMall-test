"""
测试辅助函数。

提供跨模块复用的工具方法。
"""

from __future__ import annotations

import pytest

from utils.assertions import assert_success


def get_product_with_stock(
    product_api,
    min_stock: int = 1,
    merchant_id: int | None = None,
) -> dict:
    """
    从商品列表中找第一件库存 >= min_stock 的商品。
    merchant_id 可指定卖家，用于卖家发货流程测试。
    """
    body = assert_success(product_api.list_products(page_size=50, merchant_id=merchant_id))
    for product in body["list"]:
        if product.get("stock", 0) >= min_stock:
            return product
    pytest.skip(f"没有找到库存 >= {min_stock} 的商品，跳过用例")
