# IP2Location Python Library

![PyPI](https://img.shields.io/pypi/v/IP2Location)
![PyPI - Downloads](https://img.shields.io/pypi/dm/IP2Location)
![PyPI - Python Version](https://img.shields.io/pypi/pyversions/ip2location)

This is a IP2Location Python library that enables the user to find the country, region or state, city, latitude and longitude, ZIP code, time zone, Internet Service Provider (ISP) or company name, domain name, net speed, area code, weather station code, weather station name, mobile country code (MCC), mobile network code (MNC) and carrier brand, elevation, usage type, address type and IAB category by IP address or hostname originates from. 

This library reads geo-location information from the **IP2Location BIN database** file and supports lookup for both IPv4 and IPv6 addresses.

# Developer Documentation

To learn more about installation, usage, and code examples, please visit the developer documentation at [https://ip2location-python.readthedocs.io/en/latest/index.html](https://ip2location-python.readthedocs.io/en/latest/index.html).

**Performance tip:** each `get_*` method does a full lookup. To read several fields of one address, call `get_all()` once and use the returned record.

# IP2Location BIN Databases

To use this library, you must download the IP2Location BIN database.

- Download Free IP2Location LITE databases at [https://www.ip2location.com/database/lite](https://www.ip2location.com/database/lite)
- Download IP2Location commercial databases at [https://www.ip2location.com/database/ip2location](https://www.ip2location.com/database/ip2location)

# Data License

The library code is released under the MIT license (see `LICENSE.TXT`). The databases are not covered by that license.

- `data/IP2LOCATION-LITE-DB1.BIN` and `data/IP2LOCATION-LITE-DB1.IPV6.BIN` are IP2Location LITE DB1 databases dated 28 May 2021. IP2Location LITE DB1 and DB11, IP2Proxy LITE PX1 and PX10, and ASN LITE are licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). If you use or redistribute them, you must give credit to IP2Location. Use this statement:

  > [Your site name or product name] uses the IP2Location LITE database for [IP geolocation](https://www.ip2location.com).

- The other LITE databases are covered by the [IP2Location LITE License Agreement](https://lite.ip2location.com/terms-of-use).
- IP2Location LITE and ASN LITE are updated twice a month, on the 1st and 15th (UTC). The bundled files are for tests and examples only and are out of date. Download current databases from [https://www.ip2location.com/database/lite](https://www.ip2location.com/database/lite).

See `data/README.md` for the list of bundled files.

# IPv4 versus IPv6 BIN Database

Below are general guidelines for determining whether to use the IPv4 BIN database or the IPv6 BIN database.

- Use the IPv4 BIN database if you just need to query for IPv4 addresses.
- Use the IPv6 BIN database if you need to query for both IPv4 and IPv6 addresses.

# Web Service

`IP2LocationWebService` in this library calls the IP2Location web service at `api.ip2location.com` (v2). To use the IP2Location.io API instead, install the official SDK with `pip install ip2location-io`. You can get a free API key at [https://www.ip2location.io/pricing](https://www.ip2location.io/pricing), and the documentation is at [https://ip2location-io-python.readthedocs.io](https://ip2location-io-python.readthedocs.io/en/latest/index.html).

# SDK or Library for Other Programming Languages

To learn about other readily available SDKs or libraries for different programming languages, please visit [https://www.ip2location.com/development-libraries](https://www.ip2location.com/development-libraries).

# Support

Email: [support@ip2location.com](mailto:support@ip2location.com)

URL: [https://www.ip2location.com](https://www.ip2location.com/)
