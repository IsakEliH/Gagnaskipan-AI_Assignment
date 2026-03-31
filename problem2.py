from collections import deque

my_deque = deque()

variable_dict: dict[str, int] = {}

while True:
    line = input()
    split_line = line.split()

    if "=" in line:
        key, _, value = split_line

        try:
            int_value = int(value)
            variable_dict[key] = int_value
        except ValueError:
            print("The value assigned to the key is invalid. You can try again")

    else:
        for operator in split_line:
            if operator == "+":
                y = my_deque.pop()
                x = my_deque.pop()
                my_deque.append(x + y)
            elif operator == "-":
                y = my_deque.pop()
                x = my_deque.pop()
                my_deque.append(x - y)
            elif operator == "*":
                y = my_deque.pop()
                x = my_deque.pop()
                my_deque.append(x * y)
            elif operator == "/":
                y = my_deque.pop()
                x = my_deque.pop()
                my_deque.append(x / y)
            else:
                if operator in variable_dict:
                    var = variable_dict[operator]
                    my_deque.append(var)
                else:
                    try:
                        my_deque.append(int(operator))
                    except ValueError:
                        print("There was an invalid operator")
                        break

        print(my_deque.pop())
        break
