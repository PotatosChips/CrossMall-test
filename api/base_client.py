"""
HTTP 基础客户端，封装 requests 会话与 JWT 鉴权。

Cross-Mall 接口特点:
- 参数通过 query 或 application/x-www-form-urlencoded 传递（无 JSON Body）
- 鉴权 Header: Authorization: Bearer <token>
"""

from __future__ import annotations

import requests

from config.settings import API_PREFIX, BASE_URL, TIMEOUT


class BaseClient:
    """所有 API 模块的基类，负责发起 HTTP 请求。"""

    def __init__(self, base_url: str = BASE_URL, token: str | None = None):
        # 去掉末尾斜杠，避免拼接 URL 时出现双斜杠
        self.base_url = base_url.rstrip("/")
        self.timeout = TIMEOUT
        # 使用 Session 复用 TCP 连接，并在 Header 中携带 Token
        self.session = requests.Session()
        if token:
            self.set_token(token)

    def set_token(self, token: str) -> None:
        """设置 JWT Token，后续请求自动携带 Authorization 头。"""
        self.session.headers["Authorization"] = f"Bearer {token}"

    def clear_token(self) -> None:
        """清除 Token，用于测试未登录场景。"""
        self.session.headers.pop("Authorization", None)

    def _build_url(self, path: str) -> str:
        """拼接完整 URL，path 形如 /userLogin 或 /api/userLogin。"""
        if path.startswith("/api"):
            return f"{self.base_url}{path}"
        return f"{self.base_url}{API_PREFIX}{path}"

    def request(self, method: str, path: str, **kwargs) -> requests.Response:
        """底层请求方法，统一设置超时。"""
        url = self._build_url(path)
        kwargs.setdefault("timeout", self.timeout)
        return self.session.request(method.upper(), url, **kwargs)

    def get(self, path: str, params: dict | None = None) -> requests.Response:
        return self.request("GET", path, params=params)

    def post(self, path: str, params: dict | None = None, data: dict | None = None) -> requests.Response:
        return self.request("POST", path, params=params, data=data)

    def put(self, path: str, params: dict | None = None, data: dict | None = None) -> requests.Response:
        return self.request("PUT", path, params=params, data=data)

    def delete(self, path: str, params: dict | None = None) -> requests.Response:
        return self.request("DELETE", path, params=params)
