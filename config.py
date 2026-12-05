import os
from dotenv import load_dotenv

load_dotenv()

# Секретные ключи (будут подтягиваться из настроек GitHub Secrets)
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", "")
ELEVENLABS_API_KEY = os.getenv("ELEVENLABS_API_KEY", "")
ELEVENLABS_VOICE_ID = os.getenv("ELEVENLABS_VOICE_ID", "pNInz6obpgDQGcFmaJgB")

# Настройки видео (YouTube Shorts 9:16)
VIDEO_WIDTH = 1080
VIDEO_HEIGHT = 1920
FPS = 30
TARGET_DURATION = 45

# Настройки контента и языка (можно менять: "Turkish", "English" или "Russian")
CHANNEL_LANGUAGE = "Turkish"
VIDEO_TOPIC = "Значение и сила слова Альхамдулиллях в повседневной жизни"

# Папки для работы
OUTPUT_DIR = "output"
os.makedirs(OUTPUT_DIR, exist_ok=True)
