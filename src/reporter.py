import json
from datetime import datetime

def save_json_report(target: str, results: list[dict], filename: str = "reports/scan_report.json") -> str:
    """Saves scan findings into a structured JSON file."""
    report_data = {
        "target": target,
        "scan_time": datetime.now().isoformat(),
        "total_open_ports": len(results),
        "findings": results
    }
    with open(filename, "w", encoding="utf-8") as f:
        json.dump(report_data, f, indent=4)
    return filename
