import argparse
from dataclasses import dataclass


@dataclass
class RuntimeOptions:
    max_kb: int
    input_folder: str
    base_filename: str


def parse_args():
    parser = argparse.ArgumentParser(
        description="將圖片壓縮後貼入 PPTX"
    )

    parser.add_argument(
        "--max-kb",
        type=int,
        default=None,
        help="每張圖片壓縮上限 KB，例如：--max-kb 300"
    )

    parser.add_argument(
        "--input",
        type=str,
        default=None,
        help="圖片來源資料夾，例如：--input images_marathon"
    )

    parser.add_argument(
        "--name",
        type=str,
        default=None,
        help="輸出 PPTX 基礎檔名，例如：--name taipei_marathon"
    )

    return parser.parse_args()


def ask_max_kb(default_kb: int) -> int:
    while True:
        user_input = input(
            f"請輸入每張圖片壓縮上限 KB，直接 Enter 使用 {default_kb} KB："
        ).strip()

        if user_input == "":
            return default_kb

        try:
            max_kb = int(user_input)

            if max_kb <= 0:
                print("請輸入大於 0 的數字。")
                continue

            return max_kb

        except ValueError:
            print("請輸入整數，例如：500、300、200。")


def get_runtime_options(config) -> RuntimeOptions:
    args = parse_args()

    if args.max_kb is not None:
        if args.max_kb <= 0:
            raise ValueError("--max-kb 必須是大於 0 的整數")
        max_kb = args.max_kb
    else:
        max_kb = ask_max_kb(config.default_max_kb)

    input_folder = args.input if args.input else config.image_folder
    base_filename = args.name if args.name else config.base_filename

    return RuntimeOptions(
        max_kb=max_kb,
        input_folder=input_folder,
        base_filename=base_filename
    )