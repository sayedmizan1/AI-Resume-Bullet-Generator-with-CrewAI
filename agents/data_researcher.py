# Data Researcher Agent
def extract_project_info(raw_input):
    """
    Simulates extracting structured info from user input.
    In a real CrewAI setup, this could call Gemini AI for analysis.
    """
    # Example: parse comma-separated fields
    info = {
        "project_name": raw_input.get("project_name", ""),
        "role": raw_input.get("role", ""),
        "technologies": [t.strip() for t in raw_input.get("technologies", "").split(",")],
        "responsibilities": [r.strip() for r in raw_input.get("responsibilities", "").split(",")],
        "achievements": [a.strip() for a in raw_input.get("achievements", "").split(",")]
    }
    return info
