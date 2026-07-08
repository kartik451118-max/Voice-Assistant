from __future__ import annotations

from dataclasses import dataclass

from assistant.commands import CommandHandler, CommandResult
from assistant.config import AssistantConfig
from assistant.speech import SpeechEngine, TextEngine


@dataclass
class AssistantApp:
    config: AssistantConfig
    engine: SpeechEngine | TextEngine
    handler: CommandHandler

    def greet(self) -> None:
        self.engine.say(
            f"Hello, I am {self.config.assistant_name}. "
            "Say or type help to see what I can do."
        )

    def run(self) -> None:
        self.greet()

        while True:
            user_text = self.engine.listen().strip()
            if not user_text:
                self.engine.say("I did not catch that. Please try again.")
                continue

            result = self.handler.handle(user_text)
            self.engine.say(result.message)

            if result.should_exit:
                break


def build_app(use_voice: bool | None = None) -> AssistantApp:
    config = AssistantConfig.load()
    engine = SpeechEngine.create() if use_voice is not False else TextEngine()

    if use_voice is True and isinstance(engine, TextEngine):
        print("Voice packages are unavailable, so text mode will be used.")

    handler = CommandHandler(config)
    return AssistantApp(config=config, engine=engine, handler=handler)

