import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr

sample_rate = 44100
recognizer = sr.Recognizer()

kelimeler = {
    "kolay": {
        "cetvel": "ruler",
        "kalem": "pen",
        "kalemtıraş": "sharpener",
        "silgi": "eraser"
    },
    "orta": {
        "oda": "room",
        "süt": "milk",
        "uzay": "space",
        "oyun": "game",
        "36": "thirty six"
    },
    "zor": {
        "bilgisayar": "computer",
        "üniversite": "university",
        "robot": "robot",
        "maden": "mine",
        "236": "two hundred thirty six"
    }
}

print("🎤 Telaffuz oyununa hoş geldin!")

seviye = input("Seviye seç (kolay / orta / zor): ").lower()

if seviye not in kelimeler:
    print("❌ Geçersiz seviye")
else:
    score = 0
    toplam = len(kelimeler[seviye])

    for tr, en in kelimeler[seviye].items():
        print(f"\nKelime: {tr}")
        print("👉 İngilizcesini söyle...")

        # kayıt
        recording = sd.rec(int(3 * sample_rate), samplerate=sample_rate, channels=1, dtype="int16")
        sd.wait()
        wav.write("temp.wav", sample_rate, recording)

        with sr.AudioFile("temp.wav") as source:
            audio = recognizer.record(source)

        try:
            spoken = recognizer.recognize_google(audio, language="en-US").lower()
            print("🗣 Sen dedin:", spoken)

            # küçük tolerans: kelime içeriyor mu
            if en in spoken:
                print("✅ Doğru!")
                score += 1
            else:
                print(f"❌ Yanlış! Doğru cevap: {en}")

        except sr.UnknownValueError:
            print("❌ Anlaşılmadı")
        except sr.RequestError:
            print("❌ İnternet hatası")

    print("\n🏁 Oyun bitti!")
    print(f"⭐ Skorun: {score} / {toplam}")