from pathlib import Path
from pptx import Presentation
from pptx.util import Inches
from PIL import Image
import re
import shutil

from src.image_compressor import ImageCompressor, CompressionResult


class ImageToPPTBuilder:
    SUPPORTED_EXTENSIONS = {".png", ".jpg", ".jpeg"}

    def __init__(self, slide_width=13.333, slide_height=7.5, max_image_kb=500):
        self.prs = Presentation()
        self.prs.slide_width = Inches(slide_width)
        self.prs.slide_height = Inches(slide_height)

        self.compressor = ImageCompressor(max_kb=max_image_kb)

        self.processed_image_files: list[Path] = []
        self.compressed_image_files: list[Path] = []
        self.compression_results: list[CompressionResult] = []

    def _natural_sort_key(self, path: Path):
        return [
            int(text) if text.isdigit() else text.lower()
            for text in re.split(r"(\d+)", path.name)
        ]

    def _sanitize_filename(self, name: str) -> str:
        name = name.strip()
        name = re.sub(r'[\\/:*?"<>|]', "_", name)
        name = re.sub(r"\s+", "_", name)
        return name

    def _make_unique_path(self, target_path: Path) -> Path:
        if not target_path.exists():
            return target_path

        parent = target_path.parent
        stem = target_path.stem
        suffix = target_path.suffix

        counter = 1
        while True:
            new_path = parent / f"{stem}_{counter:02d}{suffix}"
            if not new_path.exists():
                return new_path
            counter += 1

    def _get_blank_layout(self):
        return self.prs.slide_layouts[6]

    def _collect_image_files(self, image_folder: str) -> list[Path]:
        folder = Path(image_folder)

        if not folder.exists():
            raise FileNotFoundError(f"找不到資料夾：{folder.resolve()}")

        image_files = [
            file
            for file in folder.iterdir()
            if (
                file.is_file()
                and file.suffix.lower() in self.SUPPORTED_EXTENSIONS
                and not file.stem.endswith("_compressed")
            )
        ]

        image_files = sorted(image_files, key=self._natural_sort_key)

        if not image_files:
            raise FileNotFoundError(
                f"{folder.resolve()} 裡面找不到 PNG / JPG / JPEG 原始圖片"
            )

        return image_files

    def add_image_slide(self, image_path: Path):
        slide = self.prs.slides.add_slide(self._get_blank_layout())

        slide_w = self.prs.slide_width
        slide_h = self.prs.slide_height

        with Image.open(image_path) as img:
            img_w, img_h = img.size

        # 寬度貼合投影片寬度，維持圖片比例
        new_w = slide_w
        new_h = int(slide_w * img_h / img_w)

        # 水平置中
        left = int((slide_w - new_w) / 2)

        # 垂直置中
        top = int((slide_h - new_h) / 2)

        slide.shapes.add_picture(
            str(image_path),
            left,
            top,
            width=new_w,
            height=new_h
        )

    def add_images_from_folder(self, image_folder: str):
        image_files = self._collect_image_files(image_folder)

        print(f"找到 {len(image_files)} 張圖片，開始壓縮並建立 PPT...")

        for index, original_image_path in enumerate(image_files, start=1):
            print(f"\n處理第 {index} 張：{original_image_path.name}")

            compression_result = self.compressor.compress(
                image_path=original_image_path
            )

            compressed_image_path = compression_result.compressed_path

            self.add_image_slide(compressed_image_path)

            self.processed_image_files.append(original_image_path)
            self.compressed_image_files.append(compressed_image_path)
            self.compression_results.append(compression_result)

    def save_with_run_name(self, output_folder: str, run_name: str) -> Path:
        folder = Path(output_folder)
        folder.mkdir(parents=True, exist_ok=True)

        clean_run_name = self._sanitize_filename(run_name)
        output_path = folder / f"{clean_run_name}.pptx"
        output_path = self._make_unique_path(output_path)

        self.prs.save(output_path)

        print(f"\n完成輸出 PPTX：{output_path.resolve()}")
        return output_path

    def move_processed_images_to_named_folder(
        self,
        processed_root_folder: str,
        pptx_output_path: Path
    ) -> Path:
        root_folder = Path(processed_root_folder)
        root_folder.mkdir(parents=True, exist_ok=True)

        target_folder = root_folder / pptx_output_path.stem
        target_folder = self._make_unique_path(target_folder)
        target_folder.mkdir(parents=True, exist_ok=True)

        print(f"\n開始移動圖片到：{target_folder.resolve()}")

        all_files = self.processed_image_files + self.compressed_image_files

        for image_path in all_files:
            if not image_path.exists():
                continue

            target_path = target_folder / image_path.name
            target_path = self._make_unique_path(target_path)

            shutil.move(str(image_path), str(target_path))
            print(f"已移動：{image_path.name}")

        return target_folder

    def get_compression_summary(self) -> dict:
        total_original_bytes = sum(
            result.original_bytes for result in self.compression_results
        )

        total_compressed_bytes = sum(
            result.compressed_bytes for result in self.compression_results
        )

        image_count = len(self.compression_results)

        if total_original_bytes == 0:
            total_saved_ratio = 0
        else:
            total_saved_ratio = (
                1 - total_compressed_bytes / total_original_bytes
            ) * 100

        return {
            "image_count": image_count,
            "total_original_kb": total_original_bytes / 1024,
            "total_compressed_kb": total_compressed_bytes / 1024,
            "total_saved_kb": (total_original_bytes - total_compressed_bytes) / 1024,
            "total_saved_ratio": total_saved_ratio,
        }