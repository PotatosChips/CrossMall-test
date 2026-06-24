"""
Cross-Mall API 自动化测试入口。

用法:
    python main.py                  # 运行全部测试
    python main.py -k auth          # 只跑认证模块
    python main.py tests/test_cart.py  # 只跑购物车

前置条件:
    1. cross-mall 后端已启动 (默认 http://localhost:8080)
    2. MySQL + Redis 已运行，已导入 sql.sql 和 data.sql
    3. pip install -r requirements.txt
"""

import pytest

# 启动 pytest，自动读取 pytest.ini 配置
pytest.main()
