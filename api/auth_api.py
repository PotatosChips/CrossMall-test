"""用户认证相关接口: 登录 / 注册 / 登出 / 用户信息。"""

from __future__ import annotations

import requests

from api.base_client import BaseClient


class AuthApi(BaseClient):
    """封装 ApiloginController 下的接口。"""

    def login(self, username: str, password: str) -> requests.Response:
        """POST /api/userLogin — 用户登录，成功返回 token。"""
        return self.post("/userLogin", params={"username": username, "password": password})

    def user_info(self) -> requests.Response:
        """GET /api/userInfo — 获取当前登录用户信息。"""
        return self.get("/userInfo")

    def logout(self) -> requests.Response:
        """POST /api/userLogout — 登出（JWT 无状态，客户端丢弃 token 即可）。"""
        return self.post("/userLogout")

    def register_buyer(
        self,
        username: str,
        password: str,
        nickname: str = "",
        phone: str = "",
    ) -> requests.Response:
        """POST /api/userRegister — 注册买家账号（role=0）。"""
        return self.post(
            "/userRegister",
            params={
                "username": username,
                "password": password,
                "nickname": nickname,
                "phone": phone,
                "role": 0,
            },
        )

    def register_seller(
        self,
        username: str,
        password: str,
        merchant_name: str,
        region: str,
        nickname: str = "",
        description: str = "",
    ) -> requests.Response:
        """POST /api/userRegister — 注册卖家账号（role=1），需额外传店铺信息。"""
        return self.post(
            "/userRegister",
            params={
                "username": username,
                "password": password,
                "nickname": nickname,
                "role": 1,
                "merchantName": merchant_name,
                "region": region,
                "description": description,
            },
        )

    @classmethod
    def login_and_get_token(cls, username: str, password: str, base_url: str | None = None) -> str:
        """便捷方法：登录并返回 token 字符串，供 fixture 使用。"""
        client = cls(base_url=base_url) if base_url else cls()
        response = client.login(username, password)
        response.raise_for_status()
        body = response.json()
        if not body.get("success"):
            raise RuntimeError(f"登录失败: {body}")
        return body["token"]
