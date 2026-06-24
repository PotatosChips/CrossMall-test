"""商品相关接口（公开浏览 + 卖家管理）。"""

from api.base_client import BaseClient


class ProductApi(BaseClient):
    """封装 ProductController 公开商品接口。"""

    def list_products(
        self,
        category_name: str = "",
        merchant_id: int | None = None,
        region: str = "",
        keyword: str = "",
        sort: str = "",
        page: int = 1,
        page_size: int = 10,
    ):
        """GET /api/products — 分页查询商品，支持多条件筛选和排序。"""
        params: dict = {"page": page, "pageSize": page_size}
        if category_name:
            params["categoryName"] = category_name
        if merchant_id is not None:
            params["merchantId"] = merchant_id
        if region:
            params["region"] = region
        if keyword:
            params["keyword"] = keyword
        if sort:
            params["sort"] = sort
        return self.get("/products", params=params)

    def get_product(self, product_id: int):
        """GET /api/products/{productId} — 获取商品详情。"""
        return self.get(f"/products/{product_id}")


class SellerApi(BaseClient):
    """封装 SellerController 卖家商品管理接口，需 SELLER 角色。"""

    def create_product(
        self,
        product_name: str,
        category_name: str,
        price: float,
        stock: int,
        description: str = "",
    ):
        """POST /api/seller/products — 卖家上架新商品。"""
        return self.post(
            "/seller/products",
            params={
                "productName": product_name,
                "categoryName": category_name,
                "price": price,
                "description": description,
                "stock": stock,
            },
        )

    def list_products(self, keyword: str = "", page: int = 1, page_size: int = 10):
        """GET /api/seller/products — 卖家查看自己的商品列表。"""
        params: dict = {"page": page, "pageSize": page_size}
        if keyword:
            params["keyword"] = keyword
        return self.get("/seller/products", params=params)

    def get_product(self, product_id: int):
        """GET /api/seller/products/{productId} — 卖家查看商品详情。"""
        return self.get(f"/seller/products/{product_id}")

    def update_product(
        self,
        product_id: int,
        product_name: str,
        category_name: str,
        price: float,
        stock: int,
        status: int = 1,
        description: str = "",
    ):
        """PUT /api/seller/products/{productId} — 卖家更新商品信息。"""
        return self.put(
            f"/seller/products/{product_id}",
            params={
                "productName": product_name,
                "categoryName": category_name,
                "price": price,
                "description": description,
                "stock": stock,
                "status": status,
            },
        )
