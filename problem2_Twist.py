variable_dict: dict[str, int] = {}

while True:
    line = input()
    my_list: list[str] = line.split()

    if "=" in line:
        key, _, value = my_list

        try:
            int_value = int(value)
            variable_dict[key] = int_value
        except ValueError:
            print("The value assigned to the key is invalid. You can try again")

    else:

        def var_check(var: str) -> str:
            if var in variable_dict:
                return str(variable_dict[var])
            else:
                return var

        while len(my_list) > 1:
            if "*" in my_list:
                index = my_list.index("*")
                x = my_list.pop(index - 1)
                y = my_list.pop(index)

                x = var_check(x)
                y = var_check(y)

                new_numb = int(x) * int(y)
                my_list[index - 1] = str(new_numb)

            elif "/" in my_list:
                index = my_list.index("/")
                x = my_list.pop(index - 1)
                y = my_list.pop(index)

                x = var_check(x)
                y = var_check(y)

                new_numb = int(x) / int(y)
                my_list[index - 1] = str(new_numb)

            elif "+" in my_list:
                index = my_list.index("+")
                x = my_list.pop(index - 1)
                y = my_list.pop(index)

                x = var_check(x)
                y = var_check(y)

                new_numb = int(x) + int(y)
                my_list[index - 1] = str(new_numb)

            elif "-" in my_list:
                index = my_list.index("-")
                x = my_list.pop(index - 1)
                y = my_list.pop(index)

                x = var_check(x)
                y = var_check(y)

                new_numb = int(x) - int(y)
                my_list[index - 1] = str(new_numb)

        print(my_list[0])
        break

    # else:
    #     for operator in split_line:
    #         if operator == "+":
    #             y = my_deque.pop()
    #             x = my_deque.pop()
    #             my_deque.append(x + y)
    #         elif operator == "-":
    #             y = my_deque.pop()
    #             x = my_deque.pop()
    #             my_deque.append(x - y)
    #         elif operator == "*":
    #             y = my_deque.pop()
    #             x = my_deque.pop()
    #             my_deque.append(x * y)
    #         elif operator == "/":
    #             y = my_deque.pop()
    #             x = my_deque.pop()
    #             my_deque.append(x / y)
    #         else:
    #             if operator in variable_dict:
    #                 var = variable_dict[operator]
    #                 my_deque.append(var)
    #             else:
    #                 try:
    #                     my_deque.append(int(operator))
    #                 except ValueError:
    #                     print("There was an invalid operator")
    #                     break

    #     print(my_deque.pop())
    #     break
