from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
import json


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = PROJECT_ROOT / "config.json"


@dataclass(frozen=True)
class AssistantConfig:
    assistant_name: str = "Nova"
    default_city: str = "Delhi"
    custom_commands: dict[str, str] = field(default_factory=dict)

    @classmethod
    def load(cls, path: Path = CONFIG_PATH) -> "AssistantConfig":
        if not path.exists():
            return cls()

        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            raise ValueError(f"Invalid JSON in {path}: {exc}") from exc

        return cls(
            assistant_name=str(data.get("assistant_name", cls.assistant_name)),
            default_city=str(data.get("default_city", cls.default_city)),
            custom_commands={
                str(key).lower().strip(): str(value)
                for key, value in data.get("custom_commands", {}).items()
            },
        )

