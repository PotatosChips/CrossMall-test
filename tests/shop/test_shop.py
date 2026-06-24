"""地区与店铺模块测试 — 对应 RegionController / ShopController。"""

import pytest

from utils.assertions import assert_result_data, assert_result_list, assert_status, assert_success

pytestmark = [pytest.mark.shop]


def test_list_regions(shop_api):
    body = assert_success(shop_api.list_regions())
    regions = assert_result_list(body)
    assert len(regions) > 0
    assert isinstance(regions[0], str)


def test_list_shops(shop_api):
    body = assert_success(shop_api.list_shops())
    shops = assert_result_list(body)
    assert len(shops) > 0
    assert "merchantName" in shops[0]


def test_list_shops_filter_by_region(shop_api):
    body = assert_success(shop_api.list_shops(region="日本"))
    for shop in body["list"]:
        assert shop["region"] == "日本"


def test_get_shop_detail(shop_api):
    list_body = assert_success(shop_api.list_shops())
    shop_id = list_body["list"][0]["id"]
    detail_body = assert_success(shop_api.get_shop(shop_id))
    data = assert_result_data(detail_body)
    assert data["id"] == shop_id


def test_get_nonexistent_shop(shop_api):
    response = shop_api.get_shop(999999)
    assert_status(response, 200)
    assert response.json()["success"] is False
