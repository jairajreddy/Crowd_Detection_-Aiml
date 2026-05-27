def format_duration(seconds):
    """
    Convert total seconds to MM:SS format.
    """
    minutes = seconds // 60
    remaining_seconds = seconds % 60
    return f"{minutes:02d}:{remaining_seconds:02d}"


def build_summary(results):
    """
    Prepare a clean summary dictionary for the dashboard and reports.
    """
    if not results:
        return None

    return {
        "duration": format_duration(results["duration"]),
        "average_count": results["average_count"],
        "peak_count": results["peak_count"],
        "peak_time": results["peak_time"],
        "timeline": results["timeline"]
    }