from googletrans import Translator
from gtts import gTTS
import os
from windowlang import create_image_with_chinese_text

translator = Translator()

while True:
    text = input("Napisz text do przetłumaczenia na chiński: ")
    if text == "q":
        break

    result = translator.translate(text, src='pl', dest='zh-cn')

    create_image_with_chinese_text(text, result.text)
    # print(f"Polski: {text}")
    # print(f"Chiński: {result.text}")

    # Convert Chinese text to speech
    tts = gTTS(result.text, lang='zh-cn')
    tts.save("chinese.mp3")

    # Play the audio (Linux)
    os.system("mpg123 chinese.mp3")