import os
import subprocess

def get_audio_duration(audio_file):
    """Returns the duration of an audio file in seconds using mutagen (pure Python)."""
    try:
        from mutagen.mp3 import MP3
        audio = MP3(audio_file)
        duration = audio.info.length
        print(f"Audio duration: {duration:.2f}s")
        return duration
    except Exception as e:
        print(f"Duration check failed, defaulting to 5s: {e}")
        return 5.0

def create_video(image_file, audio_file, output_file):
    """
    Creates a video segment from an image and an audio file.
    Video duration is EXACTLY equal to the audio duration (gTTS narration length).
    """
    print(f"Creating video: {output_file}")

    # Pre-flight validation
    if not os.path.exists(image_file):
        raise FileNotFoundError(f"Missing image: {image_file}")
    if not os.path.exists(audio_file):
        raise FileNotFoundError(f"Missing audio: {audio_file}")

    # Step 6 — VIDEO DURATION = AUDIO DURATION EXACTLY
    duration = get_audio_duration(audio_file)

    command = [
        "ffmpeg",
        "-y",
        "-loop", "1",
        "-i", image_file,
        "-i", audio_file,
        "-c:v", "libx264",
        "-tune", "stillimage",
        "-c:a", "aac",
        "-pix_fmt", "yuv420p",
        "-t", str(duration),       # Duration = exact audio length
        "-vf", "scale=1280:720",
        output_file
    ]

    try:
        subprocess.run(command, check=True, capture_output=True)
        if os.path.exists(output_file) and os.path.getsize(output_file) > 100:
            print(f"Success: {output_file} ({duration:.2f}s)")
            return True
        else:
            raise Exception("Output file too small or missing")
    except subprocess.CalledProcessError as e:
        print(f"FFmpeg error: {e.stderr.decode()}")
        raise
