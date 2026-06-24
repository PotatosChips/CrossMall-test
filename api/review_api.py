"""评价与售后接口。"""

from api.base_client import BaseClient


class ReviewApi(BaseClient):
    """封装 ReviewController。"""

    def create_review(self, order_no: str, product_id: int, score: int, content: str = ""):
        """POST /api/reviews — 对已确认收货的订单商品评价（score 1-5）。"""
        return self.post(
            "/reviews",
            params={"orderNo": order_no, "productId": product_id, "score": score, "content": content},
        )

    def list_by_product(self, product_id: int):
        """GET /api/reviews?productId= — 按商品查评价（公开）。"""
        return self.get("/reviews", params={"productId": product_id})

    def list_by_order(self, order_no: str):
        """GET /api/reviews?orderNo= — 按订单查评价（需登录）。"""
        return self.get("/reviews", params={"orderNo": order_no})


class AfterSaleApi(BaseClient):
    """封装 AfterSaleController。"""

    def apply(self, order_no: str, sale_type: int, reason: str):
        """POST /api/after-sales — 买家申请售后（type: 1退货退款 2换货 3投诉 4仅退款）。"""
        return self.post("/after-sales", params={"orderNo": order_no, "type": sale_type, "reason": reason})

    def list_buyer(self, order_no: str = ""):
        """GET /api/after-sales — 买家查看售后列表。"""
        params = {"orderNo": order_no} if order_no else None
        return self.get("/after-sales", params=params)

    def list_seller(self):
        """GET /api/after-sales/seller — 卖家查看售后列表。"""
        return self.get("/after-sales/seller")

    def handle(self, after_sale_id: int, status: int, reply: str = "", company: str = ""):
        """PUT /api/after-sales/{id}/handle — 卖家处理售后。"""
        params: dict = {"status": status}
        if reply:
            params["reply"] = reply
        if company:
            params["company"] = company
        return self.put(f"/after-sales/{after_sale_id}/handle", params=params)
