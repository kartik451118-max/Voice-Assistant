from __future__ import annotations


class TextEngine:
    def say(self, message: str) -> None:
        print(f"Assistant: {message}")

    def listen(self) -> str:
        return input("You: ")


class SpeechEngine:
    def __init__(self, recognizer, microphone, speaker) -> None:
        self.recognizer = recognizer
        self.microphone = microphone
        self.speaker = speaker

    @classmethod
    def create(cls) -> "SpeechEngine | TextEngine":
        try:
            import pyttsx3
            import speech_recognition as sr
        except ImportError:
            return TextEngine()

        speaker = pyttsx3.init()
        recognizer = sr.Recognizer()
        microphone = sr.Microphone()
        return cls(recognizer=recognizer, microphone=microphone, speaker=speaker)

    def say(self, message: str) -> None:
        print(f"Assistant: {message}")
        self.speaker.say(message)
        self.speaker.runAndWait()

    def listen(self) -> str:
        import speech_recognition as sr

        with self.microphone as source:
            print("Listening...")
            self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = self.recognizer.listen(source)

        try:
            text = self.recognizer.recognize_google(audio)
            print(f"You: {text}")
            return text
        except sr.UnknownValueError:
            return ""
        except sr.RequestError:
            return "speech recognition service unavailable"

