"""
通用响应断言工具。

Cross-Mall 两种响应格式:
1. 标准 Result: { success, massage, data, list, total }
2. 登录等接口:   { success, token, username, nickname, role, massage }
注意: 错误信息字段名为 massage（后端拼写），不是 message。
"""

from __future__ import annotations

import requests


def assert_status(response: requests.Response, expected: int) -> None:
    """断言 HTTP 状态码。"""
    assert response.status_code == expected, (
        f"期望 HTTP {expected}，实际 {response.status_code}，响应: {response.text}"
    )


def assert_success(response: requests.Response) -> dict:
    """断言 success=true 并返回 JSON 字典。"""
    body = response.json()
    assert body.get("success") is True, f"期望 success=true，实际: {body}"
    return body


def assert_fail(response: requests.Response) -> dict:
    """断言 success=false 并返回 JSON 字典。"""
    body = response.json()
    assert body.get("success") is False, f"期望 success=false，实际: {body}"
    return body


def assert_has_token(body: dict) -> None:
    """断言登录响应包含非空 token。"""
    assert "token" in body, f"响应缺少 token: {body}"
    assert isinstance(body["token"], str) and body["token"], "token 应为非空字符串"


def assert_result_list(body: dict) -> list:
    """断言标准 Result 列表响应，返回 list 字段。"""
    assert "list" in body, f"响应缺少 list 字段: {body}"
    assert isinstance(body["list"], list), "list 应为数组"
    return body["list"]


def assert_result_data(body: dict) -> dict:
    """断言标准 Result 单对象响应，返回 data 字段。"""
    assert "data" in body, f"响应缺少 data 字段: {body}"
    assert body["data"] is not None, "data 不应为 null"
    return body["data"]
