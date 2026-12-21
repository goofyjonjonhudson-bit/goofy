import os
import anthropic
from anthropic import APIError


class ClaudeWrapper:
    """A lightweight Python wrapper for multi-turn conversations with Claude."""

    def __init__(
        self,
        model: str = "claude-sonnet-5-5",
        system_prompt: str = "You are a helpful, concise assistant.",
        max_tokens: int = 1024,
    ):
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError(
                "Missing ANTHROPIC_API_KEY environment variable. "
                "Set it before initializing ClaudeWrapper."
            )

        self.client = anthropic.Anthropic(api_key=api_key)
        self.model = model
        self.system_prompt = system_prompt
        self.max_tokens = max_tokens
        self.history: list[dict[str, str]] = []

    def ask(self, prompt: str) -> str:
        """Send a message to Claude and keep track of conversation history."""
        self.history.append({"role": "user", "content": prompt})

        try:
            response = self.client.messages.create(
                model=self.model,
                max_tokens=self.max_tokens,
                system=self.system_prompt,
                messages=self.history,
            )

            reply = "".join(
                block.text for block in response.content if block.type == "text"
            )
            self.history.append({"role": "assistant", "content": reply})
            return reply

        except APIError as err:
            # Remove the failed user message so history stays valid
            self.history.pop()
            raise RuntimeError(f"Claude API request failed: {err}") from err

    def reset(self) -> None:
        """Clear the conversation history."""
        self.history.clear()


if __name__ == "__main__":
    bot = ClaudeWrapper(
        system_prompt="You explain technical concepts in plain, simple English."
    )
    print("Claude:", bot.ask("What is an API wrapper in two sentences?"))
    print("Claude:", bot.ask("Give me one practical example of using it."))
