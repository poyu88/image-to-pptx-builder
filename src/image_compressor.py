from pathlib import Path
from dataclasses import dataclass
from PIL import Image, ImageOps


@dataclass
class CompressionResult:
    original_path: Path
    compressed_path: Path
    original_bytes: int
    compressed_bytes: int

    @property
    def original_kb(self) -> float:
        return self.original_bytes / 1024

    @property
    def compressed_kb(self) -> float:
        return self.compressed_bytes / 1024

    @property
    def saved_kb(self) -> float:
        return self.original_kb - self.compressed_kb

    @property
    def compression_ratio(self) -> float:
        if self.original_bytes == 0:
            return 0
        return (1 - self.compressed_bytes / self.original_bytes) * 100


class ImageCompressor:
    """
    將圖片等比例壓縮成小於指定 KB 的 JPG。
    壓縮後檔案會放在原始圖片同一個資料夾。
    """

    def __init__(self, max_kb: int = 500):
        self.max_bytes = max_kb * 1024
        self.quality_steps = [92, 85, 78, 70, 62, 55, 48, 42, 36, 30]
        self.resize_factor = 0.85
        self.min_width = 320

    def _to_rgb(self, img: Image.Image) -> Image.Image:
        if img.mode in ("RGBA", "LA") or "transparency" in img.info:
            rgba = img.convert("RGBA")
            white_bg = Image.new("RGB", rgba.size, (255, 255, 255))
            white_bg.paste(rgba, mask=rgba.split()[-1])
            return white_bg

        return img.convert("RGB")

    def _make_output_path(self, image_path: Path) -> Path:
        return image_path.parent / f"{image_path.stem}_compressed.jpg"

    def compress(self, image_path: Path) -> CompressionResult:
        output_path = self._make_output_path(image_path)
        original_bytes = image_path.stat().st_size

        if output_path.exists():
            output_path.unlink()

        with Image.open(image_path) as img:
            img = ImageOps.exif_transpose(img)
            img = self._to_rgb(img)

        current_img = img.copy()

        while True:
            for quality in self.quality_steps:
                current_img.save(
                    output_path,
                    format="JPEG",
                    quality=quality,
                    optimize=True,
                    progressive=True
                )

                compressed_bytes = output_path.stat().st_size

                if compressed_bytes <= self.max_bytes:
                    result = CompressionResult(
                        original_path=image_path,
                        compressed_path=output_path,
                        original_bytes=original_bytes,
                        compressed_bytes=compressed_bytes
                    )

                    print(
                        f"壓縮完成：{image_path.name} → "
                        f"{output_path.name} / "
                        f"{result.original_kb:.1f} KB → {result.compressed_kb:.1f} KB "
                        f"節省 {result.compression_ratio:.1f}%"
                    )

                    return result

            new_width = int(current_img.width * self.resize_factor)

            if new_width < self.min_width:
                raise ValueError(
                    f"無法壓縮到指定大小以下：{image_path.name}"
                )

            new_height = int(current_img.height * new_width / current_img.width)

            current_img = current_img.resize(
                (new_width, new_height),
                Image.Resampling.LANCZOS
            )