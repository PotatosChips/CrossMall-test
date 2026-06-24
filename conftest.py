"""
pytest 全局 fixture 定义。

提供:
- 各角色已登录客户端 (buyer / seller / admin)
- 无鉴权客户端 (anonymous_client)
- 向后兼容旧版 login_client / valid_credentials
"""

from __future__ import annotations

import pytest

from api.admin_api import AdminApi
from api.auth_api import AuthApi
from api.cart_api import CartApi
from api.category_api import CategoryApi
from api.order_api import OrderApi
from api.product_api import ProductApi, SellerApi
from api.review_api import AfterSaleApi, ReviewApi
from api.shop_api import ShopApi
from api.base_client import BaseClient
from config.settings import ACCOUNTS, BASE_URL, DEFAULT_ORDER


@pytest.fixture(scope="session")
def api_base_url() -> str:
    """接口根地址，如 http://localhost:8080"""
    return BASE_URL.rstrip("/")


@pytest.fixture(scope="session")
def buyer_token(api_base_url: str) -> str:
    """买家 buyer1 登录 token，整个测试会话复用。"""
    account = ACCOUNTS["buyer"]
    return AuthApi.login_and_get_token(account["username"], account["password"], api_base_url)


@pytest.fixture(scope="session")
def seller_token(api_base_url: str) -> str:
    """卖家 seller_jp 登录 token。"""
    account = ACCOUNTS["seller"]
    return AuthApi.login_and_get_token(account["username"], account["password"], api_base_url)


@pytest.fixture(scope="session")
def admin_token(api_base_url: str) -> str:
    """管理员 admin 登录 token。"""
    account = ACCOUNTS["admin"]
    return AuthApi.login_and_get_token(account["username"], account["password"], api_base_url)


@pytest.fixture
def anonymous_client(api_base_url: str) -> BaseClient:
    """无 Token 的 HTTP 客户端，测试公开接口或未登录场景。"""
    return BaseClient(base_url=api_base_url)


@pytest.fixture
def auth_api(api_base_url: str) -> AuthApi:
    """认证 API（无 token）。"""
    return AuthApi(base_url=api_base_url)


@pytest.fixture
def buyer_client(api_base_url: str, buyer_token: str) -> BaseClient:
    """买家身份客户端，可访问 cart / order 等需登录接口。"""
    return BaseClient(base_url=api_base_url, token=buyer_token)


@pytest.fixture
def seller_client(api_base_url: str, seller_token: str) -> BaseClient:
    """卖家身份客户端。"""
    return BaseClient(base_url=api_base_url, token=seller_token)


@pytest.fixture
def admin_client(api_base_url: str, admin_token: str) -> BaseClient:
    """管理员身份客户端。"""
    return BaseClient(base_url=api_base_url, token=admin_token)


@pytest.fixture
def buyer_auth(api_base_url: str, buyer_token: str) -> AuthApi:
    return AuthApi(base_url=api_base_url, token=buyer_token)


@pytest.fixture
def buyer_cart(api_base_url: str, buyer_token: str) -> CartApi:
    return CartApi(base_url=api_base_url, token=buyer_token)


@pytest.fixture
def buyer_order(api_base_url: str, buyer_token: str) -> OrderApi:
    return OrderApi(base_url=api_base_url, token=buyer_token)


@pytest.fixture
def seller_order(api_base_url: str, seller_token: str) -> OrderApi:
    return OrderApi(base_url=api_base_url, token=seller_token)


@pytest.fixture
def seller_api(api_base_url: str, seller_token: str) -> SellerApi:
    return SellerApi(base_url=api_base_url, token=seller_token)


@pytest.fixture
def admin_api(api_base_url: str, admin_token: str) -> AdminApi:
    return AdminApi(base_url=api_base_url, token=admin_token)


@pytest.fixture
def admin_category(api_base_url: str, admin_token: str) -> CategoryApi:
    return CategoryApi(base_url=api_base_url, token=admin_token)


@pytest.fixture
def product_api(api_base_url: str) -> ProductApi:
    """公开商品 API，无需登录。"""
    return ProductApi(base_url=api_base_url)


@pytest.fixture
def shop_api(api_base_url: str) -> ShopApi:
    return ShopApi(base_url=api_base_url)


@pytest.fixture
def category_api(api_base_url: str) -> CategoryApi:
    return CategoryApi(base_url=api_base_url)


@pytest.fixture
def review_api(api_base_url: str, buyer_token: str) -> ReviewApi:
    return ReviewApi(base_url=api_base_url, token=buyer_token)


@pytest.fixture
def after_sale_api(api_base_url: str, buyer_token: str) -> AfterSaleApi:
    return AfterSaleApi(base_url=api_base_url, token=buyer_token)


@pytest.fixture
def default_order_data() -> dict:
    """默认下单参数。"""
    return dict(DEFAULT_ORDER)


# ---- 向后兼容旧版 fixture ----

@pytest.fixture(scope="session")
def valid_credentials() -> dict[str, str]:
    account = ACCOUNTS["buyer"]
    return {"username": account["username"], "password": account["password"]}


@pytest.fixture
def login_client(auth_api: AuthApi):
    """旧版登录函数，兼容 tests/test_user_login.py。"""

    def _login(username: str, password: str, *, method: str = "POST"):
        if method.upper() == "GET":
            return auth_api.get("/userLogin", params={"username": username, "password": password})
        return auth_api.login(username, password)

    return _login


@pytest.fixture(scope="session")
def login_url(api_base_url: str) -> str:
    return f"{api_base_url}/api/userLogin"
