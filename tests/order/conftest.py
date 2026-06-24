import pytest


@pytest.fixture(autouse=True)
def cleanup_cart(buyer_cart):
    """每个 order 用例前后清空购物车。"""
    buyer_cart.clear_all()
    yield
    buyer_cart.clear_all()
