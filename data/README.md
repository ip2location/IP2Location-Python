# Data files

These files are used by the unit tests and the examples. They are not installed with the package.

| File | Content | Date | License |
|---|---|---|---|
| `IP2LOCATION-LITE-DB1.BIN` | IP2Location LITE DB1, IPv4 | 2021-05-28 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `IP2LOCATION-LITE-DB1.IPV6.BIN` | IP2Location LITE DB1, IPv4 and IPv6 | 2021-05-28 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) |
| `IP-COUNTRY.BIN`, `IPV6-COUNTRY.BIN` | Country-only sample databases used by the tests | 2014-12-04 | |
| `country_test_ipv4_data.txt`, `country_test_ipv6_data.txt` | Test addresses and expected country codes | | |

## Attribution

The IP2Location LITE data in this folder is licensed under CC BY-SA 4.0. If you use or redistribute it, you must credit IP2Location:

> This product uses the IP2Location LITE database for [IP geolocation](https://www.ip2location.com).

This data may be outdated. IP2Location LITE is updated twice a month, on the 1st and 15th (UTC). Download the latest version from [https://www.ip2location.com/database/lite](https://www.ip2location.com/database/lite).

## Files that are not included

`tests/test_country.py` and `tests/test_region.py` need these CSV files in this folder. The tests are skipped when a file is missing.

- `IP2LOCATION-COUNTRY-INFORMATION-BASIC.CSV`: [https://www.ip2location.com/free/country-information](https://www.ip2location.com/free/country-information)
- `IP2LOCATION-ISO3166-2.CSV`: [https://www.ip2location.com/free/iso3166-2](https://www.ip2location.com/free/iso3166-2)
