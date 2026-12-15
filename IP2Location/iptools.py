import struct
import socket
import ipaddress
from re import match

from IP2Location._utils import u

class IP2LocationIPTools(object):

    def is_ipv4(self, ip):
        if '.' in ip:
            ip_parts = ip.split('.')
            if len(ip_parts) == 4:
                for i in range(0,len(ip_parts)):
                    if str(ip_parts[i]).isdigit():
                        if int(ip_parts[i]) > 255:
                            return False
                    else:
                        return False
                pattern = r'^([0-9]{1,3}[.]){3}[0-9]{1,3}$'
                if match(pattern, ip) is not None:
                    return True
            else:
                return False
        else:
            return False
        return False

    def is_ipv6(self, ip):
        try:
            socket.inet_pton(socket.AF_INET6, ip)
        except socket.error:  # not a valid address
            return False
        return True
    
    def ipv4_to_decimal(self, ip):
        try:
            ipnum = struct.unpack('!L', socket.inet_pton(socket.AF_INET, ip))[0]
        except (socket.error, OSError, ValueError):
            # ipnum = -1
            return
        return ipnum
    
    def decimal_to_ipv4(self, decimal):
        if str(decimal).isdigit() is False:
            return
        if (int(decimal) > 4294967295):
            return
        else:
            return (socket.inet_ntoa(struct.pack('!I', int(decimal))))
    
    def ipv6_to_decimal(self, ip):
        if self.is_ipv6(ip) is False:
            return
        return(int(ipaddress.ip_address(u(ip))))
    
    def decimal_to_ipv6(self, decimal):
        if str(decimal).isdigit() is False:
            return
        if int(decimal) > 340282366920938463463374607431768211455:
            return
        result = ipaddress.IPv6Address(int(decimal))
        if (result.ipv4_mapped != None):
            return('::ffff:' + str(result.ipv4_mapped))
        else:
            return str(result)
    
    def ipv4_to_cidr(self, from_ip, to_ip):
        if self.is_ipv4(from_ip) is False:
            return
        if self.is_ipv4(to_ip) is False:
            return
        try:
            startip = ipaddress.IPv4Address(u(from_ip))
            endip = ipaddress.IPv4Address(u(to_ip))
            ar = [ipaddr for ipaddr in ipaddress.summarize_address_range(startip, endip)]
        except ValueError:
            return
        ar1 = []
        for i in range(len(ar)):
            ar1.append(str(ar[i]))
        return (ar1)
    
    def ipv6_to_cidr(self, from_ip, to_ip):
        if self.is_ipv6(from_ip) is False:
            return
        if self.is_ipv6(to_ip) is False:
            return
        try:
            startip = ipaddress.IPv6Address(u(from_ip))
            endip = ipaddress.IPv6Address(u(to_ip))
            ar = [ipaddr for ipaddr in ipaddress.summarize_address_range(startip, endip)]
        except ValueError:
            return
        ar1 = []
        for i in range(len(ar)):
            ar1.append(str(ar[i]))
        return (ar1)
    
    def cidr_to_ipv4(self, cidr):
        return self._cidr_to_range(cidr, 4)

    def cidr_to_ipv6(self, cidr):
        return self._cidr_to_range(cidr, 6)

    def _cidr_to_range(self, cidr, version):
        # Returns None for invalid input or the wrong address family
        try:
            cidr = u(cidr)
            if '/' not in cidr:
                return
            net = ipaddress.ip_network(cidr, False)
        except ValueError:
            return
        if net.version != version:
            return
        return({"ip_start": str(net[0]), "ip_end": str(net[-1])})

    def compressed_ipv6(self, ip):
        if self.is_ipv6(ip) is False:
            return
        return ((ipaddress.IPv6Address(u(ip)).compressed))
    
    def expand_ipv6(self, ip):
        if self.is_ipv6(ip) is False:
            return
        return ((ipaddress.IPv6Address(u(ip)).exploded))
