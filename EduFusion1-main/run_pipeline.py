import json
import os
import glob
import re
import time
from dotenv import load_dotenv

load_dotenv(".env.local")

# CORE PIPELINE IMPORTS
from image_generator import generate_image
from prompt_generator import generate_visual_prompt
from generate_scene_audio import generate_scene_audio
from video_builder import create_video
from merge_videos import merge_videos

def cleanup():
    """Remove all generated scene files from a previous run."""
    print("Cleaning old generated files...")
    for f in glob.glob("public/scene_*"):
        try:
            os.remove(f)
        except:
            pass
    if os.path.exists("public/final_video.mp4"):
        try:
            os.remove("public/final_video.mp4")
        except:
            pass

def extract_scenes(scene_lines):
    """
    Step 4 — SPLIT SCENE BOX INTO INDIVIDUAL SCENES.
    Each non-empty line from the storyboard becomes its own scene.
    scene_text is used directly — no modification, no generation.
    """
    scenes = []
    for i, line in enumerate(scene_lines):
        line = line.strip()
        if line:  # Skip blank lines
            scenes.append({
                "scene_number": i + 1,
                "scene_text": line   # EXACT text, never modified
            })
    return scenes

def load_data():
    """Load topic, interest, and storyboard from output.json (written by the API route)."""
    topic = "Educational Concept"
    interest = "General Interest"
    explanation_data = {}

    if os.path.exists("output.json"):
        for encoding in ['utf-8', 'utf-8-sig', 'utf-16le']:
            try:
                with open("output.json", "r", encoding=encoding) as f:
                    raw = f.read()
                if not raw.strip():
                    continue
                if "Result:" in raw:
                    raw = raw.split("Result:", 1)[1].strip()
                if "{" in raw:
                    raw = raw[raw.find("{"):]
                    data = json.loads(raw)
                    if "explanation" in data:
                        explanation_data = data["explanation"]
                        topic = data.get("concept", topic)
                        interest = data.get("interest", interest)
                    elif "concept" in data:
                        topic = data["concept"]
                        interest = data.get("interest", interest)
                        explanation_data = data.get("explanation", data)
                    else:
                        explanation_data = data
                    break
            except:
                pass

    if interest == "General Interest":
        interest = explanation_data.get("analogy_works", interest)

    return explanation_data, topic, interest

def main():
    print("Starting video generation pipeline...")
    print("=" * 40)

    # Pre-run cleanup
    cleanup()

    explanation_data, topic, interest = load_data()
    print(f"Topic    : {topic}")
    print(f"Interest : {interest}")

    # Extract raw scene lines from storyboard, scene, or any list
    if "storyboard" in explanation_data and explanation_data["storyboard"]:
        raw_lines = explanation_data["storyboard"]
    elif "scene" in explanation_data and explanation_data["scene"]:
        raw_lines = explanation_data["scene"]
    else:
        raw_lines = ["Understanding your topic through visualized analogies."]

    # Step 4 — Build scenes list from exact scene text
    scenes = extract_scenes(raw_lines)
    print(f"Scenes   : {len(scenes)}")
    print("=" * 40)

    video_files = []

    # Step 7 — Loop: every scene gets its own image, audio, and video
    for scene in scenes:
        number = scene["scene_number"]
        scene_text = scene["scene_text"]   # SINGLE SOURCE OF TRUTH

        print(f"\nProcessing scene: {number}")
        print(f"Scene text: {scene_text}")

        # STEP 5 — Image from Topic + Interest + Scene Text (Hugging Face API)
        image_file = f"public/scene_{number}.png"
        generate_image(topic, interest, scene_text, image_file)

        # STEP 3 — Audio explains concept dynamically (Groq + gTTS)
        audio_file = f"public/scene_{number}.mp3"
        generate_scene_audio(scene_text, topic, interest, audio_file)

        # STEP 6 — Video duration = audio duration
        video_file = f"public/scene_{number}.mp4"
        try:
            create_video(image_file, audio_file, video_file)
        except Exception as e:
            print(f"Video creation failed for scene {number}: {e}")
            continue

        print(f"Image  : {image_file}")
        print(f"Audio  : {audio_file}")
        print(f"Video  : {video_file}")

        if os.path.exists(video_file):
            video_files.append(video_file)

    # STEP 5 — Merge all segments into final_video.mp4
    print("\n" + "=" * 40)
    if video_files:
        with open("videos.txt", "w") as f:
            for vid in video_files:
                f.write(f"file '{vid}'\n")
        merge_videos()
        print(f"Done. {len(video_files)} scenes merged into public/final_video.mp4")
    else:
        print("ERROR: No video segments were generated.")

if __name__ == "__main__":
    main()
