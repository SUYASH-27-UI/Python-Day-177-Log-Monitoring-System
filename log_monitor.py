from collections import Counter
from datetime import datetime

LOG_FILE = "server.log"
REPORT_FILE = "log_report.txt"

levels = Counter()
alerts = []

try:
    with open(LOG_FILE, "r") as file:

        for line in file:
            line = line.strip()

            if not line:
                continue

            parts = line.split(" ", 2)

            if len(parts) < 3:
                continue

            timestamp = parts[0] + " " + parts[1]
            message = parts[2]

            if " ERROR " in f" {message} ":
                levels["ERROR"] += 1
                alerts.append(line)

            elif " WARNING " in f" {message} ":
                levels["WARNING"] += 1
                alerts.append(line)

            elif " INFO " in f" {message} ":
                levels["INFO"] += 1

    print("\n===== SERVER LOG REPORT =====")
    print("INFO:", levels["INFO"])
    print("WARNING:", levels["WARNING"])
    print("ERROR:", levels["ERROR"])

    print("\n===== ALERTS =====")

    if alerts:
        for alert in alerts:
            print(alert)
    else:
        print("No alerts found.")

    with open(REPORT_FILE, "w") as report:

        report.write("SERVER LOG REPORT\n")
        report.write("=================\n")
        report.write(
            f"Generated: {datetime.now()}\n\n"
        )

        for level, count in levels.items():
            report.write(f"{level}: {count}\n")

        report.write("\nALERT DETAILS\n")

        for alert in alerts:
            report.write(alert + "\n")

    print("\nReport saved:", REPORT_FILE)

except FileNotFoundError:
    print("Error: server.log file not found!")
