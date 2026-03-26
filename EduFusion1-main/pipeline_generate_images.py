import json
import os
import glob
import requests
import re
from image_generator import generate_image
from prompt_generator import generate_visual_prompt

def cleanup():
    # STEP 1 — CLEANUP OLD FILES BEFORE EVERY RUN
    print("Cleaning old generated files...")
    # Clean files starting with 'scene_' in public/
    files = glob.glob("public/scene_*")
    for f in files:
        try:
            os.remove(f)
        except: pass
        
    # Clean old final video
    if os.path.exists("public/final_video.mp4"):
        try:
            os.remove("public/final_video.mp4")
        except: pass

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
                        # Identify topic/interest from different potential JSON levels
                        if "explanation" in data:
                            explanation_data = data["explanation"]
                            topic = data.get("concept", topic)
                            interest = data.get("interest", interest)
                        elif "concept" in data:
                             topic = data["concept"]
                             interest = data.get("interest", interest)
                             explanation_data = data.get("explanation", {})
                        else:
                            explanation_data = data
                        break
            except: pass
    
    # Final backup from analogy field
    if interest == "General Interest":
        interest = explanation_data.get("analogy_works", interest)

    return explanation_data, topic, interest

def run_pipeline():
    # Perform cleanup first
    cleanup()

    print("Starting image generation pipeline...")
    explanation_data, topic, interest = load_explanation_data()
    
    print(f"Topic: {topic} | Interest: {interest}")
    
    # Step 4 — CREATE UNIQUE FILENAMES PER TOPIC
    safe_topic = re.sub(r'[^a-zA-Z0-9]', '_', topic.lower()).strip('_')
    
    # Extract scenes (Step 6 — ENSURE EACH SCENE GENERATES ITS OWN IMAGE)
    if "storyboard" in explanation_data:
        scenes = [{"number": i+1, "text": t} for i, t in enumerate(explanation_data["storyboard"])]
    elif "scene" in explanation_data:
        scenes = [{"number": i+1, "text": t} for i, t in enumerate(explanation_data["scene"])]
    else:
        scenes = [{"number": 1, "text": "Starting the educational visualization."}]

    print(f"Processing {len(scenes)} segments...")

    for scene in scenes:
        number = scene["number"]
        scene_text = scene["text"]
        
        # STEP 3 — PASS TOPIC AND INTEREST INTO PROMPT
        prompt = generate_visual_prompt(scene_text, topic, interest)

        # Update Filenames (Step 4)
        image_file = f"public/scene_{number}_{safe_topic}.png"
        print(f"Generating {image_file}...")

        try:
            generate_image(prompt, image_file)
            if os.path.exists(image_file):
                print(f"SUCCESS: Created {image_file}")
            else:
                raise Exception("File not produced")
        except Exception as e:
            print(f"ERROR for {image_file}: {e}")
            # Ensure it works even if AI fails (Neutral Unsplash)
            os.system(f'ffmpeg -y -hide_banner -loglevel error -f lavfi -i color=c=forestgreen:s=1280x720 -frames:v 1 "{image_file}"')
