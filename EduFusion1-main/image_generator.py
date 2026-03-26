from huggingface_hub import InferenceClient
from PIL import Image
import os

HF_API_KEY = os.getenv("HUGGINGFACE_API_KEY")

# Initialize InferenceClient
# If HF_API_KEY is None, it might fail or try anonymously. 
client = InferenceClient(api_key=HF_API_KEY)

def generate_image(topic, interest, scene_text, filename):
    print("Generating image using Hugging Face")
    print("Topic:", topic)
    print("Interest:", interest)
    print("Scene:", scene_text)

    prompt = f"""
Create a clear educational illustration.

Topic:
{topic}

Student Interest:
{interest}

Scene Description:
{scene_text}

IMPORTANT:
The image must visually represent the action described in the scene.
Do not generate random images.
Do not generate symbolic images.
Do not ignore the scene.

---
VISUAL RULES
Show the characters performing the action
Show the environment described
Show the main objects mentioned

---
STYLE
Educational illustration
Clear storytelling
Classroom-friendly
Simple characters
Bright colors
Non-violent

---
GOAL
A student should understand the scene by looking at the image.
"""

    try:
        # Generate image using Hugging Face FLUX model
        image = client.text_to_image(
            prompt=prompt,
            model="black-forest-labs/FLUX.1-schnell"
        )
        image.save(filename)
        print("Image saved:", filename)

    except Exception as e:
        print("Image generation failed:", e)
        print("Creating fallback placeholder image")
        # Create a plain gray placeholder if the API fails
        img = Image.new("RGB", (1280, 720), color=(200, 200, 200))
        img.save(filename)
