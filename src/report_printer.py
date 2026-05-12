def print_compression_report(summary: dict):
    print("\n========== 壓縮報告 ==========")
    print(f"處理圖片數量：{summary['image_count']} 張")
    print(f"原始總大小：{summary['total_original_kb']:.1f} KB")
    print(f"壓縮後總大小：{summary['total_compressed_kb']:.1f} KB")
    print(f"節省大小：{summary['total_saved_kb']:.1f} KB")
    print(f"壓縮比例：{summary['total_saved_ratio']:.1f}%")
    print("==============================")