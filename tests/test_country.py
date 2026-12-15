# -*- coding: utf-8 -*-

import pytest

import os, IP2Location

CSV_FILE = os.path.join("data", "IP2LOCATION-COUNTRY-INFORMATION-BASIC.CSV")

if not os.path.isfile(CSV_FILE):
    pytest.skip(CSV_FILE + " is not found. Download it from https://www.ip2location.com/free/country-information", allow_module_level=True)

country = IP2Location.Country(CSV_FILE)

def test_country_code_field():
    country_information = country.get_country_info("US")
    assert "country_code" in country_information

def test_country_code_value():
    country_information = country.get_country_info("US")
    assert country_information["country_code"] == "US"

def test_capital():
    country_information = country.get_country_info("MY")
    assert country_information["capital"] == "Kuala Lumpur"