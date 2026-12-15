# -*- coding: utf-8 -*-

import pytest

import os, IP2Location

CSV_FILE = os.path.join("data", "IP2LOCATION-ISO3166-2.CSV")

if not os.path.isfile(CSV_FILE):
    pytest.skip(CSV_FILE + " is not found. Download it from https://www.ip2location.com/free/iso3166-2", allow_module_level=True)

region = IP2Location.Region(CSV_FILE)

def test_region_code():
    region_code = region.get_region_code("US", "California")
    assert "US-CA" == region_code
