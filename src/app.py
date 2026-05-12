from src.config import AppConfig
from src.cli_options import get_runtime_options
from src.run_context import build_run_name
from src.ppt_builder import ImageToPPTBuilder
from src.report_printer import print_compression_report


class ImageToPPTApp:
    def __init__(self, config: AppConfig):
        self.config = config

    def run(self):
        options = get_runtime_options(self.config)
        run_name = build_run_name(options.base_filename)

        print(f"\n圖片來源資料夾：{options.input_folder}")
        print(f"本次圖片壓縮上限：{options.max_kb} KB")
        print(f"本次輸出檔名：{run_name}.pptx\n")

        builder = ImageToPPTBuilder(
            slide_width=self.config.slide_width,
            slide_height=self.config.slide_height,
            max_image_kb=options.max_kb
        )

        builder.add_images_from_folder(options.input_folder)

        pptx_output_path = builder.save_with_run_name(
            output_folder=self.config.output_folder,
            run_name=run_name
        )

        builder.move_processed_images_to_named_folder(
            processed_root_folder=self.config.processed_root_folder,
            pptx_output_path=pptx_output_path
        )

        summary = builder.get_compression_summary()
        print_compression_report(summary)

        print("\n全部完成。")