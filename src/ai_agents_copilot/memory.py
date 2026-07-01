from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class AgentMemory:
    """Compact shared memory passed between agents."""

    entries: list[str] = field(default_factory=list)

    def add(self, agent: str, content: str) -> None:
        summary = content.strip().replace("\n", " ")
        if len(summary) > 360:
            summary = f"{summary[:357]}..."
        self.entries.append(f"{agent}: {summary}")

    def context(self) -> str:
        if not self.entries:
            return "No previous context yet."
        return "\n".join(f"- {entry}" for entry in self.entries)

