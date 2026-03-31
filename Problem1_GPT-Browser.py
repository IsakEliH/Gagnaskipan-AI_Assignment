def main() -> None:
    back_stack: list[str] = []
    forward_stack: list[str] = []
    current_page: str | None = None

    while True:
        try:
            command = input().strip()
        except EOFError:
            break

        if not command:
            continue

        parts = command.split(maxsplit=1)
        action = parts[0].lower()

        if action == "visit":
            if len(parts) != 2 or not parts[1].strip():
                print("error")
                continue

            new_page = parts[1].strip()

            if current_page is not None:
                back_stack.append(current_page)

            current_page = new_page
            forward_stack.clear()
            print(current_page)

        elif action == "back":
            if current_page is None or not back_stack:
                print("error")
            else:
                forward_stack.append(current_page)
                current_page = back_stack.pop()
                print(current_page)

        elif action == "forward":
            if current_page is None or not forward_stack:
                print("error")
            else:
                back_stack.append(current_page)
                current_page = forward_stack.pop()
                print(current_page)

        else:
            print("error")


if __name__ == "__main__":
    main()