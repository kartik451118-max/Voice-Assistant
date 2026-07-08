from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from urllib.parse import quote_plus
from urllib.request import urlopen
import json
import webbrowser

from assistant.config import AssistantConfig


@dataclass(frozen=True)
class CommandResult:
    message: str
    should_exit: bool = False


class CommandHandler:
    def __init__(self, config: AssistantConfig) -> None:
        self.config = config

    def handle(self, raw_text: str) -> CommandResult:
        text = " ".join(raw_text.lower().strip().split())

        if not text:
            return CommandResult("Please say or type a command.")

        if text in {"exit", "quit", "stop", "bye", "goodbye"}:
            return CommandResult("Goodbye. Have a productive day.", should_exit=True)

        if text in {"help", "what can you do"}:
            return CommandResult(self._help())

        if text in {"hello", "hi", "hey"}:
            return CommandResult(f"Hello! I am {self.config.assistant_name}.")

        if "time" in text:
            return CommandResult(datetime.now().strftime("The time is %I:%M %p."))

        if "date" in text:
            return CommandResult(datetime.now().strftime("Today is %A, %d %B %Y."))

        if text.startswith("search "):
            query = raw_text.strip()[7:].strip()
            return self._search(query)

        if text.startswith("open "):
            target = raw_text.strip()[5:].strip()
            return self._open(target)

        if text.startswith("weather"):
            city = raw_text.strip()[7:].strip() or self.config.default_city
            return self._weather(city)

        custom_response = self.config.custom_commands.get(text)
        if custom_response:
            return CommandResult(custom_response)

        return CommandResult(
            "Sorry, I do not know that command yet. Try help, time, date, "
            "search, open, weather, or exit."
        )

    def _help(self) -> str:
        return (
            "You can say hello, time, date, search followed by a topic, "
            "open followed by a website, weather followed by a city, or exit."
        )

    def _search(self, query: str) -> CommandResult:
        if not query:
            return CommandResult("Please tell me what to search for.")

        url = f"https://www.google.com/search?q={quote_plus(query)}"
        webbrowser.open(url)
        return CommandResult(f"I opened a web search for {query}.")

    def _open(self, target: str) -> CommandResult:
        if not target:
            return CommandResult("Please tell me which website to open.")

        shortcuts = {
            "google": "https://www.google.com",
            "youtube": "https://www.youtube.com",
            "gmail": "https://mail.google.com",
            "github": "https://github.com",
            "wikipedia": "https://www.wikipedia.org",
        }
        url = shortcuts.get(target.lower(), target)

        if not url.startswith(("http://", "https://")):
            url = "https://" + url

        webbrowser.open(url)
        return CommandResult(f"I opened {target}.")

    def _weather(self, city: str) -> CommandResult:
        if not city:
            return CommandResult("Please give me a city name for the weather.")

        try:
            encoded_city = quote_plus(city)
            with urlopen(f"https://wttr.in/{encoded_city}?format=j1", timeout=8) as response:
                payload = json.loads(response.read().decode("utf-8"))
        except Exception:
            return CommandResult(
                "I could not fetch the weather right now. Please check your internet connection."
            )

        current = payload["current_condition"][0]
        temperature = current["temp_C"]
        condition = current["weatherDesc"][0]["value"]
        feels_like = current["FeelsLikeC"]
        return CommandResult(
            f"The weather in {city} is {condition}, {temperature} degrees Celsius, "
            f"feels like {feels_like} degrees."
        )

