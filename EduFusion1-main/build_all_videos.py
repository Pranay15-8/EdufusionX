import os
import json
import re
from video_builder import create_video

def load_explanation_data():
    explanation_data = {}
    topic = "Educational Concept"
    interest = "General Interest"
    
    if os.path.exists("output.json"):
        for encoding in ['utf-16le', 'utf-8-sig', 'utf-8']:
            try:
                with open("output.json", "r", encoding=encoding) as f:
                    raw = f.read()
                    if not raw.strip(): continue
                    if "Result:" in raw:
                        raw = raw.split("Result:", 1)[1].strip()
                    if "{" in raw:
                        raw = raw[raw.find("{"):]
                        data = json.loads(raw)
                        # Identify topic/interest from different JSON levels
                        if "explanation" in data:
                            explanation_data = data["explanation"]
                            topic = data.get("concept", topic)
                        elif "concept" in data:
                             topic = data["concept"]
                             explanation_data = data.get("explanation", {})
                        else:
                            explanation_data = data
                        break
            except: pass
    return explanation_data, topic

def build_all_videos():
    print("Building all video segments...")
    
    explanation_data, topic = load_explanation_data()
    # Step 4 — CREATE UNIQUE FILENAMES PER TOPIC
    safe_topic = re.sub(r'[^a-zA-Z0-9]', '_', topic.lower()).strip('_')
    
    # Verification scenes: Check as many as we can find (Max 15)
    valid_videos = []
    for i in range(1, 16):
        image_file = f"public/scene_{i}_{safe_topic}.png"
        audio_file = f"public/scene_{i}_{safe_topic}.mp3"
        video_file = f"public/scene_{i}_{safe_topic}.mp4"
        
        if os.path.exists(image_file) and os.path.exists(audio_file):
            print(f"Creating segment {i}: {image_file} + {audio_file}...")
            try:
                create_video(image_file, audio_file, video_file)
                valid_videos.append(video_file)
            except Exception as e:
                print(f"Error creating video_{i}: {e}")
        else:
            # Once we stop finding files, we stop building segments
            if i > 1: # We need at least one segment
                break
    
    # Create the videos.txt file for merge_videos.py (FFmpeg concat)
    with open("videos.txt", "w") as f:
        for vid in valid_videos:
            if os.path.exists(vid):
                # Ensure we use forward slashes for the FFmpeg concat file
                clean_vid = vid.replace('\\', '/')
                f.write(f"file '{clean_vid}'\n")
    
    print(f"Segment creation complete. Found {len(valid_videos)} segments.")
