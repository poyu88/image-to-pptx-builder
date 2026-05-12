import argparse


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


def get_max_kb(default_kb: int) -> int:
    args = parse_args()

    if args.max_kb is not None:
        if args.max_kb <= 0:
            raise ValueError("--max-kb 必須是大於 0 的整數")
        return args.max_kb

    return ask_max_kb(default_kb)