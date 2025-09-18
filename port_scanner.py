import socket
import sys
from common_ports import ports_and_services

def get_open_ports(target, port_range, verbose=False):
    def is_valid_ip(ip):
        try:
            socket.inet_aton(ip)
            return True
        except socket.error:
            return False
    
    if is_valid_ip(target):
        ip_address = target
        hostname = target
    else:
        if target.replace('.', '').replace(':', '').isdigit() or '.' in target and all(part.isdigit() for part in target.split('.')):
            return "Error: Invalid IP address"
        try:
            ip_address = socket.gethostbyname(target)
            hostname = target
        except socket.gaierror:
            return "Error: Invalid hostname"
    
    open_ports = []
    
    for port in range(port_range[0], port_range[1] + 1):
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(5)
        
        try:
            result = sock.connect_ex((ip_address, port))
            if result == 0:
                open_ports.append(port)
        except:
            pass
        finally:
            sock.close()
    
    if not verbose:
        return open_ports
    else:
        if not open_ports:
            return f"Open ports for {hostname} ({ip_address})\nPORT     SERVICE"
        
        result_lines = [f"Open ports for {hostname} ({ip_address})"]
        result_lines.append("PORT     SERVICE")
        
        for port in open_ports:
            service_name = ports_and_services.get(port, "unknown")
            result_lines.append(f"{port:<8} {service_name}")
        
        return "\n".join(result_lines)