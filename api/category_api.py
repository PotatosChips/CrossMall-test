"""商品分类接口。"""

from api.base_client import BaseClient


class CategoryApi(BaseClient):
    """封装 CategoryController 与 AdminController 中的分类接口。"""

    def list_categories(self):
        """GET /api/categories — 公开接口，获取所有分类。"""
        return self.get("/categories")

    def create_category(self, category_name: str, sort: int = 0):
        """POST /api/admin/categories — 管理员新增分类。"""
        return self.post("/admin/categories", params={"categoryName": category_name, "sort": sort})

    def update_category(self, category_id: int, category_name: str, sort: int = 0):
        """PUT /api/admin/categories/{id} — 管理员更新分类。"""
        return self.put(
            f"/admin/categories/{category_id}",
            params={"categoryName": category_name, "sort": sort},
        )

    def delete_category(self, category_id: int):
        """DELETE /api/admin/categories/{id} — 管理员删除分类。"""
        return self.delete(f"/admin/categories/{category_id}")
