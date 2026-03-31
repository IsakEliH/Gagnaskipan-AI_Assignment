from __future__ import annotations
from datetime import datetime

import sys


ERROR_MESSAGE = "ERROR"


class BrowserHistory:
    def __init__(self) -> None:
        self.current_page: str | None = None
        self.back_stack: list[str] = []
        self.forward_stack: list[str] = []
        self.history_dict: dict[str, str] = {}

    def _add_history(self, page: str) -> None:
        if page in self.history_dict:
            self.history_dict.pop(page)
        self.history_dict[page] = str(datetime.now().strftime("%H:%M:%S"))

    def visit(self, page_name: str) -> str:
        if self.current_page is not None:
            self.back_stack.append(self.current_page)
        self.current_page = page_name
        self.forward_stack.clear()
        self._add_history(page_name)
        return page_name

    def back(self) -> str:
        if self.current_page is None or not self.back_stack:
            raise ValueError("No page available in the back history.")

        self.forward_stack.append(self.current_page)
        self.current_page = self.back_stack.pop()
        self._add_history(self.current_page)
        return self.current_page

    def forward(self) -> str:
        if self.current_page is None or not self.forward_stack:
            raise ValueError("No page available in the forward history.")

        self.back_stack.append(self.current_page)
        self.current_page = self.forward_stack.pop()
        self._add_history(self.current_page)
        return self.current_page

    def history(self) -> list:
        size: int = len(max(self.history_dict, key=len))
        return [f"{str(x):<{size}} | {self.history_dict[x]}" for x in self.history_dict]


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

    if command == "history":
        if argument:
            raise ValueError("The history command does not take an argument.")
        return "HISTORY.#!.%#!/.)&.(&%)_CODE"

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
            if result == "HISTORY.#!.%#!/.)&.(&%)_CODE":
                my_history: list[str] = history.history()
                for h in my_history:
                    print(h)
            else:
                print(result)


if __name__ == "__main__":
    main()
