from dataclasses import dataclass


@dataclass
class AppConfig:
    image_folder: str = "images"
    output_folder: str = "output_pptx"
    processed_root_folder: str = "processed_images"
    base_filename: str = "taipei_marathon_governance"
    default_max_kb: int = 500
    slide_width: float = 13.333
    slide_height: float = 7.5