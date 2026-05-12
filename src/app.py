from src.config import AppConfig
from src.cli_options import get_max_kb
from src.run_context import build_run_name
from src.ppt_builder import ImageToPPTBuilder


class ImageToPPTApp:
    def __init__(self, config: AppConfig):
        self.config = config

    def run(self):
        max_image_kb = get_max_kb(self.config.default_max_kb)
        run_name = build_run_name(self.config.base_filename)

        print(f"\n本次圖片壓縮上限：{max_image_kb} KB")
        print(f"本次輸出檔名：{run_name}.pptx\n")

        builder = ImageToPPTBuilder(
            slide_width=self.config.slide_width,
            slide_height=self.config.slide_height,
            max_image_kb=max_image_kb
        )

        builder.add_images_from_folder(self.config.image_folder)

        pptx_output_path = builder.save_with_run_name(
            output_folder=self.config.output_folder,
            run_name=run_name
        )

        builder.move_processed_images_to_named_folder(
            processed_root_folder=self.config.processed_root_folder,
            pptx_output_path=pptx_output_path
        )

        print("\n全部完成。")