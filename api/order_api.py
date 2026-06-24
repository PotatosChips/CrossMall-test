"""订单与物流接口。"""

from api.base_client import BaseClient


class OrderApi(BaseClient):
    """封装 OrderController 买家与卖家订单接口。"""

    # ---- 买家端 ----

    def create_order(self, pay_type: int, address: str, receiver_name: str, receiver_phone: str):
        """POST /api/order — 从购物车创建订单（创建后购物车清空）。"""
        return self.post(
            "/order",
            params={
                "payType": pay_type,
                "address": address,
                "receiverName": receiver_name,
                "receiverPhone": receiver_phone,
            },
        )

    def list_orders(self):
        """GET /api/order — 买家订单列表。"""
        return self.get("/order")

    def get_order(self, order_no: str):
        """GET /api/order/{orderNo} — 买家查看订单详情。"""
        return self.get(f"/order/{order_no}")

    def update_receiver(self, order_no: str, pay_type: int, address: str, receiver_name: str, receiver_phone: str):
        """PUT /api/order/{orderNo}/receiver — 待支付订单修改收货信息。"""
        return self.put(
            f"/order/{order_no}/receiver",
            params={
                "payType": pay_type,
                "address": address,
                "receiverName": receiver_name,
                "receiverPhone": receiver_phone,
            },
        )

    def pay_order(self, order_no: str):
        """POST /api/order/{orderNo}/pay — 支付订单（状态 0→1）。"""
        return self.post(f"/order/{order_no}/pay")

    def confirm_order(self, order_no: str):
        """POST /api/order/{orderNo}/confirm — 确认收货（状态 2→3）。"""
        return self.post(f"/order/{order_no}/confirm")

    def delete_order(self, order_no: str):
        """DELETE /api/order/{orderNo} — 删除待支付订单。"""
        return self.delete(f"/order/{order_no}")

    # ---- 卖家端 ----

    def list_seller_orders(self):
        """GET /api/order/seller — 卖家查看订单列表。"""
        return self.get("/order/seller")

    def get_seller_order(self, order_no: str):
        """GET /api/order/{orderNo}/seller — 卖家查看订单详情。"""
        return self.get(f"/order/{order_no}/seller")

    def ship_order(self, order_no: str, company: str, estimated_arrival: str = "", content: str = ""):
        """POST /api/order/{orderNo}/ship — 卖家发货。"""
        params: dict = {"company": company}
        if estimated_arrival:
            params["estimatedArrival"] = estimated_arrival
        if content:
            params["content"] = content
        return self.post(f"/order/{order_no}/ship", params=params)

    def update_logistics(self, order_no: str, status: int, company: str = "", estimated_arrival: str = ""):
        """PUT /api/order/{orderNo}/logistics — 卖家更新物流状态。"""
        params: dict = {"status": status}
        if company:
            params["company"] = company
        if estimated_arrival:
            params["estimatedArrival"] = estimated_arrival
        return self.put(f"/order/{order_no}/logistics", params=params)

    def add_track(self, order_no: str, content: str, track_time: str = ""):
        """POST /api/order/{orderNo}/tracks — 卖家添加物流轨迹。"""
        params: dict = {"content": content}
        if track_time:
            params["trackTime"] = track_time
        return self.post(f"/order/{order_no}/tracks", params=params)
