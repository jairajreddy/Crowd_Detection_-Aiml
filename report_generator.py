import os


def generate_report(summary):
    """
    Generate a text report from analytics summary.
    Returns relative path to the report file.
    """

    # Create reports folder
    reports_dir = os.path.join("static", "reports")
    os.makedirs(reports_dir, exist_ok=True)

    report_path = os.path.join(reports_dir, "crowd_report.txt")

    with open(report_path, "w", encoding="utf-8") as f:
        f.write("============================================\n")
        f.write("      AI CROWD ANALYTICS REPORT\n")
        f.write("============================================\n\n")

        f.write(f"Video Duration      : {summary['duration']}\n")
        f.write(f"Average Crowd Count : {summary['average_count']}\n")
        f.write(f"Peak Crowd Count    : {summary['peak_count']}\n")
        f.write(f"Peak Crowd Time     : {summary['peak_time']}\n\n")

        f.write("============================================\n")
        f.write("TIMELINE ANALYSIS\n")
        f.write("============================================\n")
        f.write("Time\tPeople Count\n")
        f.write("--------------------------------------------\n")

        for item in summary["timeline"]:
            f.write(f"{item['time']}\t{item['count']}\n")

    # Return path relative to /static
    return "reports/crowd_report.txt"