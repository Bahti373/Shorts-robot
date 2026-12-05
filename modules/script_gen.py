import json
from openai import OpenAI
import config

client = OpenAI(api_key=config.OPENAI_API_KEY)

def generate_script(topic: str, language: str) -> dict:
    prompt = f"""
    Создай сценарий для вертикального видео YouTube Shorts (длительность 40-50 секунд) на тему: "{topic}".
    Язык озвучки, заголовка, описания и субтитров: {language}.
    
    Разбей видео ровно на 5 сцен. Верни ответ строго в формате JSON без лишнего текста:
    {{
        "title": "Цепляющий заголовок до 60 символов с #Shorts",
        "description": "Короткое описание видео с 3-5 хештегами",
        "scenes": [
            {{
                "scene_number": 1,
                "narration": "Текст озвучки для этой сцены (2-3 коротких предложения)",
                "image_prompt": "Детальный промпт на английском языке для генерации вертикальной картинки 9:16 в атмосферном кинематографичном стиле, без текста на изображении"
            }}
        ]
    }}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Ты профессиональный сценарист вирусных YouTube Shorts. Отвечай только валидным JSON."},
            {"role": "user", "content": prompt}
        ],
        response_format={"type": "json_object"},
        temperature=0.7
    )

    return json.loads(response.choices[0].message.content)
