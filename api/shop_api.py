"""地区与店铺接口。"""

from api.base_client import BaseClient


class ShopApi(BaseClient):
    """封装 RegionController 与 ShopController。"""

    def list_regions(self):
        """GET /api/regions — 获取所有地区列表。"""
        return self.get("/regions")

    def list_shops(self, region: str = "", keyword: str = "", page: int = 1, page_size: int = 10):
        """GET /api/shops — 分页查询店铺，支持地区和关键词筛选。"""
        params = {"page": page, "pageSize": page_size}
        if region:
            params["region"] = region
        if keyword:
            params["keyword"] = keyword
        return self.get("/shops", params=params)

    def get_shop(self, shop_id: int):
        """GET /api/shops/{shopId} — 获取店铺详情。"""
        return self.get(f"/shops/{shop_id}")
