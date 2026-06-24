"""
Cross-Mall 项目全局配置。

对应 Java 项目: C:\\Users\\Administrator\\Desktop\\java\\cross-mall
默认服务地址: http://localhost:8080/api
"""

import os

# 接口根地址（不含 /api 后缀），可通过环境变量 API_BASE_URL 覆盖
# cross-mall 本地默认 8080；若通过 Nginx 反代则可能是 http://localhost
BASE_URL = os.getenv("API_BASE_URL", "http://localhost")

# 单次 HTTP 请求超时时间（秒）
TIMEOUT = int(os.getenv("API_TIMEOUT", "10"))

# API 统一前缀
API_PREFIX = "/api"

# 测试账号（与 cross-mall/data.sql 种子数据一致，密码均为 123456）
ACCOUNTS = {
    # 买家账号
    "buyer": {"username": "buyer1", "password": "123456", "role": 0},
    "buyer2": {"username": "buyer2", "password": "123456", "role": 0},
    # 卖家账号（seller_jp 对应 merchantId=1）
    "seller": {"username": "seller_jp", "password": "123456", "role": 1},
    "seller_us": {"username": "seller_us", "password": "123456", "role": 1},
    # 管理员账号
    "admin": {"username": "admin", "password": "123456", "role": 2},
}

# 默认下单/收货测试数据（键名与 OrderApi.create_order 参数一致）
DEFAULT_ORDER = {
    "pay_type": 1,
    "address": "北京市朝阳区测试地址1号",
    "receiver_name": "测试收货人",
    "receiver_phone": "13800138000",
}
