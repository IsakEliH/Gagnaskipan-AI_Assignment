from __future__ import annotations

import sys


ERROR_MESSAGE = "ERROR"


class BrowserHistory:
    def __init__(self) -> None:
        self.current_page: str | None = None
        self.back_stack: list[str] = []
        self.forward_stack: list[str] = []

    def visit(self, page_name: str) -> str:
        if self.current_page is not None:
            self.back_stack.append(self.current_page)
        self.current_page = page_name
        self.forward_stack.clear()
        return page_name

    def back(self) -> str:
        if self.current_page is None or not self.back_stack:
            raise ValueError("No page available in the back history.")

        self.forward_stack.append(self.current_page)
        self.current_page = self.back_stack.pop()
        return self.current_page

    def forward(self) -> str:
        if self.current_page is None or not self.forward_stack:
            raise ValueError("No page available in the forward history.")

        self.back_stack.append(self.current_page)
        self.current_page = self.forward_stack.pop()
        return self.current_page


def execute_command(history: BrowserHistory, command_line: str) -> str | None:
    stripped = command_line.strip()
    if not stripped:
        return None

    command, _, argument = stripped.partition(" ")
    argument = argument.strip()

    if command == "visit":
        if not argument:
            raise ValueError("The visit command requires a page name.")
        return history.visit(argument)

    if command == "back":
        if argument:
            raise ValueError("The back command does not take an argument.")
        return history.back()

    if command == "forward":
        if argument:
            raise ValueError("The forward command does not take an argument.")
        return history.forward()

    raise ValueError(f"Unknown command: {command}")


def main() -> None:
    history = BrowserHistory()

    for line in sys.stdin:
        try:
            result = execute_command(history, line)
        except ValueError:
            print(ERROR_MESSAGE)
            continue

        if result is not None:
            print(result)


if __name__ == "__main__":
    main()
