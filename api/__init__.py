"""Cross-Mall API 封装层，按业务模块划分。"""

from api.auth_api import AuthApi
from api.base_client import BaseClient

__all__ = ["BaseClient", "AuthApi"]
