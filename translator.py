from googletrans import Translator
from gtts import gTTS
import os

translator = Translator()
text = input("Napisz text do przetłumaczenia na chiński: ")

result = translator.translate(text, src='pl', dest='zh-cn')
print(f"Polski: {text}")
print(f"Chiński: {result.text}")

# Convert Chinese text to speech
tts = gTTS(result.text, lang='zh-cn')
tts.save("chinese.mp3")

# Play the audio (Linux)
os.system("mpg123 chinese.mp3")