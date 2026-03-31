from collections import deque

my_deque = deque()

variable_dict: dict[str, int] = {}

while True:
    line = input()
    split_line = line.split()

    if "=" in line:
        key, _, value = split_line
        variable_dict[key] = int(value)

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
                    my_deque.append(int(operator))

        print(my_deque.pop())
        break
