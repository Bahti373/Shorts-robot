import os
import shutil
import config
from modules.script_gen import generate_script
from modules.media_gen import create_media_assets
from modules.video_editor import create_video
from modules.youtube_uploader import upload_short

def run_pipeline():
    print(f"1. Генерируем сценарий на языке: {config.CHANNEL_LANGUAGE}...")
    script_data = generate_script(config.VIDEO_TOPIC, config.CHANNEL_LANGUAGE)
    print(f"Заголовок: {script_data['title']}")

    print("2. Генерируем озвучку и вертикальные картинки...")
    assets = create_media_assets(script_data)

    print("3. Собираем готовый видеоролик...")
    video_path = create_video(assets)
    print(f"Видео готово: {video_path}")

    print("4. Загружаем видео на YouTube...")
    video_id = upload_short(
        video_path=video_path,
        title=script_data["title"],
        description=script_data["description"],
        privacy_status="private"
    )
    print(f"Готово! Видео загружено на YouTube, ID: {video_id}")

    # Очищаем временные файлы после успешной загрузки
    if os.path.exists(config.OUTPUT_DIR):
        shutil.rmtree(config.OUTPUT_DIR)
        os.makedirs(config.OUTPUT_DIR, exist_ok=True)

if __name__ == "__main__":
    run_pipeline()
