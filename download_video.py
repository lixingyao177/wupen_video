import urllib.request
import os
import sys

# All 10 video segments from the page
segments = [
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_011683655475000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_021683656314000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_031683657458000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_041683658712000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_051683659435000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_061683659867000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_071683661401000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_081683661533000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_091683661993000.mp4",
    "http://wupen-video.oss-cn-shanghai.aliyuncs.com/course-video/%E5%BC%A0%E5%B0%9A%E6%AD%A6_%E6%99%BA%E8%83%BD%E8%A7%84%E5%88%92%E4%B8%8E%E5%9F%8E%E5%B8%82%E8%A7%84%E5%88%92%E8%8C%83%E5%BC%8F%E8%BD%AC%E5%9E%8B_Sub_101683662272000.mp4",
]

output_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "video_segments")
os.makedirs(output_dir, exist_ok=True)

def reporthook(block_num, block_size, total_size):
    if total_size > 0:
        percent = min(100, block_num * block_size * 100 / total_size)
        done = block_num * block_size
        sys.stdout.write(f"\r  {percent:.0f}% ({done/1024/1024:.1f}MB / {total_size/1024/1024:.1f}MB)")
        sys.stdout.flush()

print(f"Downloading {len(segments)} video segments to: {output_dir}")
print()

downloaded = []
for i, url in enumerate(segments):
    filename = f"seg_{i+1:02d}.mp4"
    filepath = os.path.join(output_dir, filename)
    downloaded.append(filepath)

    if os.path.exists(filepath):
        size_mb = os.path.getsize(filepath) / 1024 / 1024
        print(f"[{i+1}/{len(segments)}] {filename} already exists ({size_mb:.1f}MB), skipping")
        continue

    print(f"[{i+1}/{len(segments)}] Downloading {filename}...")
    try:
        urllib.request.urlretrieve(url, filepath, reporthook)
        size_mb = os.path.getsize(filepath) / 1024 / 1024
        print(f"\r  Done ({size_mb:.1f}MB)" + " " * 30)
    except Exception as e:
        print(f"\n  Error: {e}")
        if os.path.exists(filepath):
            os.remove(filepath)

print()
print("All segments downloaded.")
print(f"Saved to: {output_dir}")

# Write a concat file list for ffmpeg
concat_file = os.path.join(output_dir, "concat_list.txt")
with open(concat_file, "w", encoding="utf-8") as f:
    for filepath in downloaded:
        if os.path.exists(filepath):
            f.write(f"file '{filepath}'\n")

print(f"Concat list written to: {concat_file}")
print()
print("To merge segments into one video, run:")
print(f'  ffmpeg -f concat -safe 0 -i "{concat_file}" -c copy "output.mp4"')
