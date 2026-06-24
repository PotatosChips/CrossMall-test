"""购物车接口。"""

from api.base_client import BaseClient


class CartApi(BaseClient):
    """封装 CartController，所有接口需登录。"""

    def add_item(self, product_id: int, quantity: int = 1):
        """POST /api/cart — 添加商品到购物车。"""
        return self.post("/cart", params={"productId": product_id, "quantity": quantity})

    def list_items(self):
        """GET /api/cart — 获取当前用户购物车列表。"""
        return self.get("/cart")

    def update_quantity(self, cart_id: int, quantity: int):
        """PUT /api/cart/{id} — 修改购物车商品数量。"""
        return self.put(f"/cart/{cart_id}", params={"quantity": quantity})

    def delete_item(self, cart_id: int):
        """DELETE /api/cart/{id} — 删除购物车条目。"""
        return self.delete(f"/cart/{cart_id}")

    def clear_all(self):
        """清空购物车：先查列表再逐条删除，供测试 teardown 使用。"""
        response = self.list_items()
        if response.status_code != 200:
            return
        for item in response.json().get("list") or []:
            self.delete_item(item["id"])
