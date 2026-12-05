import os
import PIL.Image
from moviepy.editor import ImageClip, AudioFileClip, concatenate_videoclips
import config

# Совместимость для новых версий Pillow
if not hasattr(PIL.Image, 'ANTIALIAS'):
    PIL.Image.ANTIALIAS = PIL.Image.Resampling.LANCZOS

def create_video(assets: list, output_filename: str = "final_short.mp4") -> str:
    clips = []
    
    for item in assets:
        audio_clip = AudioFileClip(item["audio"])
        duration = audio_clip.duration + 0.3
        
        img_clip = (
            ImageClip(item["image"])
            .set_duration(duration)
            .resize(height=config.VIDEO_HEIGHT)
        )
        
        # Обрезка или центрирование строго под формат 1080x1920
        img_clip = img_clip.crop(
            x_center=img_clip.w / 2,
            y_center=img_clip.h / 2,
            width=config.VIDEO_WIDTH,
            height=config.VIDEO_HEIGHT
        )
        
        # Плавное приближение (эффект оживления картинки)
        img_clip = img_clip.resize(lambda t: 1 + 0.04 * t)
        img_clip = img_clip.set_audio(audio_clip)
        clips.append(img_clip)
        
    final_video = concatenate_videoclips(clips, method="compose")
    output_path = os.path.join(config.OUTPUT_DIR, output_filename)
    
    final_video.write_videofile(
        output_path,
        fps=config.FPS,
        codec="libx264",
        audio_codec="aac",
        threads=2
    )
    
    for clip in clips:
        clip.close()
    final_video.close()
    
    return output_path
