import re

def generate_visual_prompt(scene_text, topic, interest):
    """
    Builds the AI image generation prompt.
    Scene text is the PRIMARY driver — topic and interest only add context/style.
    """
    clean_scene = re.sub(r'[^a-zA-Z0-9 ]', ' ', scene_text).strip()

    prompt = f"""
Create a realistic educational illustration.

TOPIC:
{topic}

STUDENT INTEREST:
{interest}

SCENE TEXT:
{scene_text}

MANDATORY VISUAL MATCH
The image must show the specific action described in the scene.
Do not generate symbolic or abstract substitutes.
Do not generate unrelated objects.

SCENE EXTRACTION INSTRUCTIONS
Identify:
- Main subject
- Main action
- Location
- Supporting objects

Then render those elements visually.

VISUAL REQUIREMENTS
The image must include:
- Characters performing the action
- Environment matching the scene
- Objects referenced in the scene

NEGATIVE CONSTRAINTS
Do NOT generate:
- Playground equipment
- Nature scenery
- Generic stock photos
- Random environments
- Symbolic metaphors
Unless explicitly mentioned in the scene.

STYLE
Educational illustration
Clear storytelling
Real-world context
Classroom-friendly visuals

GOAL
A student should understand the scene by looking at the image alone.
"""
    return prompt


def build_search_keywords(scene_text, topic, interest):
    """
    Extracts the best Unsplash search keywords from the scene text.
    Scene text keywords are PRIMARY. Interest is added for environment flavour.
    Used as fallback when AI generation fails.
    """
    stop = {
        "the", "and", "that", "this", "from", "with", "into", "over",
        "being", "their", "each", "what", "then", "have", "while",
        "both", "them", "they", "which", "will", "just", "some"
    }

    # Extract meaningful words from scene text (PRIMARY SOURCE)
    scene_words = re.findall(r'\b[a-zA-Z]{4,}\b', scene_text.lower())
    scene_keywords = [w for w in scene_words if w not in stop]

    # Extract interest keyword (for setting/environment)
    interest_word = re.findall(r'\b[a-zA-Z]{4,}\b', interest.lower())
    interest_keywords = [w for w in interest_word if w not in stop]

    # Scene text drives the search, interest influences environment
    combined = scene_keywords[:3] + interest_keywords[:1]
    return "+".join(combined) if combined else "education+concept"
