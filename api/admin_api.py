"""管理员接口。"""

from api.base_client import BaseClient


class AdminApi(BaseClient):
    """封装 AdminController，需 ADMIN 角色。"""

    def list_users(self):
        """GET /api/admin/users — 获取所有用户列表。"""
        return self.get("/admin/users")

    def update_user_status(self, user_id: int, status: int):
        """PUT /api/admin/users/{id}/status — 启用/禁用用户（0禁用 1启用）。"""
        return self.put(f"/admin/users/{user_id}/status", params={"status": status})
