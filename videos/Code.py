import cv2
import os
import zipfile
import shutil

# Supported video extensions
video_extensions = (".mp4", ".mov", ".avi", ".mkv")

# Detect all videos in current directory
video_files = [f for f in os.listdir() if f.lower().endswith(video_extensions)]

if not video_files:
    raise ValueError("No video files found in current directory.")

print("Videos detected:", video_files)

# Create fresh frames directory
frames_dir = "all_extracted_frames"
if os.path.exists(frames_dir):
    shutil.rmtree(frames_dir)
os.makedirs(frames_dir)

total_saved = 0
img_counter = 1

for video_filename in video_files:
    print(f"\nProcessing: {video_filename}")

    cap = cv2.VideoCapture(video_filename)
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    if fps == 0:
        print("Skipping (could not read FPS).")
        continue

    duration_seconds = int(total_frames / fps)

    for sec in range(duration_seconds):
        frame_number = int(sec * fps)
        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
        ret, frame = cap.read()

        if ret:
            frame_name = f"img_{img_counter}.jpg"
            frame_path = os.path.join(frames_dir, frame_name)
            cv2.imwrite(frame_path, frame)
            total_saved += 1
            img_counter += 1

    cap.release()

print(f"\nTotal frames extracted: {total_saved}")

# Create ZIP
zip_filename = "ALL_VIDEOS_FRAMES.zip"

with zipfile.ZipFile(zip_filename, 'w', zipfile.ZIP_DEFLATED) as zipf:
    for file in sorted(os.listdir(frames_dir)):
        zipf.write(os.path.join(frames_dir, file), arcname=file)

print("ZIP created successfully.")
print("Done.")