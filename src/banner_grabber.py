import socket

def grab_banner(target_ip: str, port: int, timeout: float = 2.0) -> str:
    """Connects to an open port and attempts to read the service banner."""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            sock.connect((target_ip, port))
            banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
            return banner if banner else "No banner returned"
    except Exception:
        return "Service banner unavailable"
