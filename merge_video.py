import os
import sys

seg_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "video_segments")
output_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "智能规划与城市规划范式转型.mp4")

# Get all segments in order
segments = sorted([f for f in os.listdir(seg_dir) if f.startswith("seg_") and f.endswith(".mp4")])

print(f"Found {len(segments)} segments")
total_size = sum(os.path.getsize(os.path.join(seg_dir, s)) for s in segments)
print(f"Total size: {total_size / 1024 / 1024 / 1024:.2f} GB")
print(f"Output: {output_file}")
print()

# Simple binary concatenation
# MP4 segments from same encoding can be concatenated directly
with open(output_file, "wb") as out:
    for i, seg in enumerate(segments):
        seg_path = os.path.join(seg_dir, seg)
        seg_size = os.path.getsize(seg_path)
        print(f"[{i+1}/{len(segments)}] Merging {seg} ({seg_size / 1024 / 1024:.1f} MB)...")

        with open(seg_path, "rb") as inp:
            while True:
                chunk = inp.read(8 * 1024 * 1024)  # 8MB chunks
                if not chunk:
                    break
                out.write(chunk)

        print(f"  Done")

final_size = os.path.getsize(output_file)
print(f"\nMerge complete: {final_size / 1024 / 1024 / 1024:.2f} GB")
print(f"Saved to: {output_file}")
