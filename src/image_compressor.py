from pathlib import Path
from PIL import Image, ImageOps


class ImageCompressor:
    """
    將圖片等比例壓縮成小於指定 KB 的 JPG。
    壓縮後檔案會放在原始圖片同一個資料夾。
    例如：
    投影片1.png → 投影片1_compressed.jpg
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
        """
        壓縮檔放在原始圖片同一個資料夾。
        """
        return image_path.parent / f"{image_path.stem}_compressed.jpg"

    def compress(self, image_path: Path) -> Path:
        output_path = self._make_output_path(image_path)

        # 如果之前有同名壓縮檔，先刪掉，避免使用舊檔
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

                file_size = output_path.stat().st_size

                if file_size <= self.max_bytes:
                    print(
                        f"壓縮完成：{image_path.name} → "
                        f"{output_path.name} / {file_size / 1024:.1f} KB"
                    )
                    return output_path

            new_width = int(current_img.width * self.resize_factor)

            if new_width < self.min_width:
                raise ValueError(
                    f"無法壓縮到 500 KB 以下：{image_path.name}"
                )

            new_height = int(current_img.height * new_width / current_img.width)

            current_img = current_img.resize(
                (new_width, new_height),
                Image.Resampling.LANCZOS
            )