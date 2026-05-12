from datetime import datetime


def build_run_name(base_filename: str) -> str:
    time_text = datetime.now().strftime("%Y%m%d-%H%M")
    return f"{base_filename}_{time_text}"