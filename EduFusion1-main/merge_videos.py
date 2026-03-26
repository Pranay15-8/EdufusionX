import time
import os
import subprocess

def merge_videos():
    print("Merging video segments into public/final_video.mp4...")
    
    if not os.path.exists("videos.txt"):
        print("Error: videos.txt not found. No segments to merge.")
        return

    # Check if videos.txt has at least one entry
    with open("videos.txt", "r") as f:
        lines = f.readlines()
    if not lines:
        print("Error: videos.txt is empty.")
        return

    os.makedirs("public", exist_ok=True)
    
    # FFmpeg concat command - using '-y' to overwrite and '-safe 0' for varied paths
    command = [
        "ffmpeg", "-y",
        "-f", "concat",
        "-safe", "0",
        "-i", "videos.txt",
        "-c", "copy",
        "public/final_video.mp4"
    ]
    
    try:
        subprocess.run(command, check=True, capture_output=True)
        if os.path.exists("public/final_video.mp4"):
            print("Successfully created public/final_video.mp4")
    except subprocess.CalledProcessError as e:
        print(f"Error merging videos: {e.stderr.decode()}")
        # Final emergency fallback if the merge failed (create an empty file as per original code)
        with open("public/final_video.mp4", "w") as f:
            f.write("")
