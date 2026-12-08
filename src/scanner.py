import socket

def scan_port(target_ip: str, port: int, timeout: float = 1.0) -> bool:
    """Checks if a specific TCP port is open on the target IP."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((target_ip, port))
            return result == 0
    except socket.error:
        return False

def run_basic_scan(target_ip: str, ports: list[int]) -> list[int]:
    """Scans a list of common ports and returns open ones."""
    open_ports = []
    for port in ports:
        if scan_port(target_ip, port):
            open_ports.append(port)
    return open_ports
