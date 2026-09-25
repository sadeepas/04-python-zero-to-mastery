"""
Capstone: System Telemetry & Automation Toolkit
"""
import os, sys, platform
from datetime import datetime

def run_telemetry():
    report = {
        "timestamp": datetime.now().isoformat(),
        "platform": platform.platform(),
        "python_version": sys.version.split()[0],
        "working_directory": os.getcwd(),
        "files_in_scope": len(os.listdir("."))
    }
    print("
=== SYSTEM AUTOMATION TELEMETRY ===")
    for key, val in report.items():
        print(f"{key:<20}: {val}")
    print("===================================
")

if __name__ == "__main__":
    run_telemetry()
