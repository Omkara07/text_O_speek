from gtts import gTTS
import os

file = open("dialogue.txt", 'r').read()

speech = gTTS(text=file, lang='en', slow=False)
speech.save("dialogue.mp3")
os.system("dialogue.mp3")