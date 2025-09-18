"""ai_agents_guide

Мини-библиотека для примеров и утилит из гайда.
"""

from dataclasses import dataclass
from typing import Protocol, Any


class Tool(Protocol):
    def __call__(self, prompt: str) -> str: ...


@dataclass
class SimpleAgent:
    llm: Any
    tools: list[Tool] | None = None

    def run(self, task: str) -> str:
        context = ""
        if self.tools:
            context = "\n".join(tool(task) for tool in self.tools)
        return self.llm(f"Задача: {task}\nКонтекст: {context}")
