import os
import base64
from openai import OpenAI
from elevenlabs.client import ElevenLabs
import config

openai_client = OpenAI(api_key=config.OPENAI_API_KEY)
eleven_client = ElevenLabs(api_key=config.ELEVENLABS_API_KEY)

def generate_voice(text: str, output_path: str) -> str:
    audio = eleven_client.text_to_speech.convert(
        voice_id=config.ELEVENLABS_VOICE_ID,
        output_format="mp3_44100_128",
        text=text,
        model_id="eleven_multilingual_v2"
    )
    with open(output_path, "wb") as f:
        for chunk in audio:
            f.write(chunk)
    return output_path

def generate_image(prompt: str, output_path: str) -> str:
    response = openai_client.images.generate(
        model="gpt-image-2.6-flare",
        prompt=prompt,
        size="1024x1536",
        quality="medium",
        n=1
    )
    image_base64 = response.data[0].b64_json
    img_data = base64.b64decode(image_base64)
    with open(output_path, "wb") as f:
        f.write(img_data)
    return output_path

def create_media_assets(script_data: dict) -> list:
    assets = []
    for scene in script_data["scenes"]:
        num = scene["scene_number"]
        audio_file = os.path.join(config.OUTPUT_DIR, f"scene_{num}.mp3")
        image_file = os.path.join(config.OUTPUT_DIR, f"scene_{num}.png")
        
        generate_voice(scene["narration"], audio_file)
        generate_image(scene["image_prompt"], image_file)
        
        assets.append({
            "scene_number": num,
            "audio": audio_file,
            "image": image_file,
            "text": scene["narration"]
        })
    return assets
