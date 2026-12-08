from scanner import run_basic_scan
from banner_grabber import grab_banner
from reporter import save_json_report

COMMON_PORTS = [21, 22, 23, 25, 53, 80, 110, 443, 3306, 8080]

def main():
    print("=== NetGuard: Basic Network & Port Scanner ===")
    target = input("Enter target IP or hostname (e.g., 127.0.0.1): ").strip()
    if not target:
        print("Invalid target.")
        return

    print(f"\n[*] Scanning {target} on common ports...")
    open_ports = run_basic_scan(target, COMMON_PORTS)

    findings = []
    for port in open_ports:
        banner = grab_banner(target, port)
        print(f"[+] Port {port} OPEN | Banner: {banner}")
        findings.append({"port": port, "status": "open", "banner": banner})

    if findings:
        report_path = save_json_report(target, findings)
        print(f"\n[✓] Scan complete. Report saved to {report_path}")
    else:
        print("\n[-] No open ports found among common ports.")

if __name__ == "__main__":
    main()
