import sounddevice as sd
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator
import random
import time

sample_rate = 44100
duration = 4
max_errors = 3
score = 0
errors = 0
dsf = ""


words_by_level = {
    "easy":["собака", "кот", "улыбка", "скорость", "любовь", "жизнь"],
    "medium":["звук", "музыка", "крутой", "очки", "игра" "играть"],
    "hard":["ученый", "погода", "один", "тихий", "дурак", "экран"]
}

print("👋приветствую тебя в игре где тебе нужно говорить перевод слов на английском языке👋")
print("выбери уровень сложности есть easy, medium, hard")
level = input (">>> ").strip().lower()
while level not in words_by_level:
    print("такого уровня не существует. Попробуй снова")
    level = input (">>> ").strip().lower()

word_list = words_by_level[level]
random.shuffle(word_list)

print(f"\n уровень сложности: {level.capitalize()}")
print("сейчас появится слово на русском языке от тебя требуется произнести его на английском")
time.sleep(2)

recognizer = sr.Recognizer()
translator = Translator()

for word in word_list:
    print(f"\n слово: {word}")

    print("🗣Говори слово на английском")
    recording = sd.rec(int(duration * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
    sd.wait()
    wav.write("output.wav", sample_rate, recording)
    print("🔊распознавание речи🔊")

    try:
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
        
        recognized = recognizer.recognize_google(audio, language="en-US").lower()
        print("ты сказал", recognized)

        translation = translator.translate(word, src="ru", dest="en").text.lower()
        print("перевод:", translation)

        # Сравнение ответа
        if recognized == translation:
            score += 1
            print("✅ Верно! +1 очко")
        else:
            errors += 1
            print(f"❌ Неверно. Ожидалось: {translation}. Ошибок: {errors}/{max_errors}")

        if errors >= max_errors:
            print("\n💀 Игра окончена. Ты допустил 3 ошибки.")
            break

    except sr.UnknownValueError:
        errors += 1
        print(f"😕 Не удалось распознать речь. Ошибок: {errors}/{max_errors}")
        if errors >= max_errors:
            print("\n💀 Игра окончена. Ты допустил 3 ошибки.")
            break

    except sr.RequestError as e:
        print(f"❗️ Ошибка сервиса: {e}")
        break
        
if errors == 0:
    dsf = "отлично😍"
elif errors == 1:
    dsf = "хорошо😀"
elif errors == 2:
    dsf = "плохо😕"
else:
    dsf = "ужасно🤢"


# === Итоги ===
print(f"\n🏁 Конец игры. Твой счёт: {score}")
print(dsf)
