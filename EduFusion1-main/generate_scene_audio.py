from gtts import gTTS
import os

import os
from gtts import gTTS
from groq import Groq

def generate_scene_audio(scene_text, topic, analogy, filename):
    """
    Generates narration audio that dynamically explains the concept using the analogy and the scene text.
    The narration is constructed using Groq LLM then passed to gTTS.
    """
    print(f"Generating audio: {filename}")
    
    try:
        # Initialize Groq client
        groq_api_key = os.getenv("GROQ_API_KEY")
        if not groq_api_key:
            raise ValueError("GROQ_API_KEY environment variable is missing.")
            
        client = Groq(api_key=groq_api_key)

        # Build the exact prompt structure as required
        system_prompt = f"""Construct ONLY the spoken educational narration script for a video scene.
You must strictly follow this structural flow:

1. "Imagine the following situation. [Describe the {analogy} here]"
2. Describe what is happening clearly in that analogy.
3. Hook it to the topic: "This situation is similar to the concept of {topic}."
4. Relate it to the current scene: {scene_text}
5. Explain why this situation occurs and its result using simple language suitable for students.

IMPORTANT: Output ONLY the seamless spoken script. Do NOT include any headers, labels, or instructions in your output."""

        # Generate the dynamic narration script
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": system_prompt}],
            temperature=0.7,
            max_tokens=250,
        )
        generated_analogy_narration = completion.choices[0].message.content.strip()

        print(f"Narration text:\n{generated_analogy_narration}")

        # Generate audio using exactly gTTS (Unchanged method)
        tts = gTTS(text=generated_analogy_narration, lang='en', slow=False)
        tts.save(filename)
        
        if os.path.exists(filename) and os.path.getsize(filename) > 100:
            print(f"Audio saved: {filename}")
            return True
            
    except Exception as e:
        print(f"Audio generation error: {e}")

    # Fallback logic remains unchanged
    if not os.path.exists(filename) or os.path.getsize(filename) < 100:
        print(f"Falling back to silent audio: {filename}")
        os.system(
            f'ffmpeg -y -hide_banner -loglevel error '
            f'-f lavfi -i anullsrc=r=44100:cl=mono -t 4 "{filename}"'
        )

    return os.path.exists(filename)

