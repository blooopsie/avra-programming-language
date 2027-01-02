def match_sq(str, index):
    n = str
    depth = 0
    
    depth_list = []
    
    for x in n:
        if x == "[":
            depth += 1
            depth_list.append(depth)
        elif x == "]":
            depth -= 1
            depth_list.append(depth)
        else:
            depth_list.append(depth)
    
    this_ptr = index
    this_depth = depth_list[this_ptr]
    
    if n[this_ptr] == "[":
        while this_ptr + 1 < len(n):
            this_ptr += 1
            if n[this_ptr] == "]" and depth_list[this_ptr] == this_depth - 1:
                return this_ptr
    elif n[this_ptr] == "]":
        while this_ptr + 1 < len(n):
            this_ptr -= 1
            if n[this_ptr] == "[" and depth_list[this_ptr] == this_depth + 1:
                return this_ptr

def match_circ(str, index):
    n = str
    depth = 0
    
    depth_list = []
    
    for x in n:
        if x == "(":
            depth += 1
            depth_list.append(depth)
        elif x == ")":
            depth -= 1
            depth_list.append(depth)
        else:
            depth_list.append(depth)
    
    this_ptr = index
    this_depth = depth_list[this_ptr]
    
    if n[this_ptr] == "(":
        while this_ptr + 1 < len(n):
            this_ptr += 1
            if n[this_ptr] == ")" and depth_list[this_ptr] == this_depth - 1:
                return this_ptr
    elif n[this_ptr] == ")":
        while this_ptr + 1 < len(n):
            this_ptr -= 1
            if n[this_ptr] == "(" and depth_list[this_ptr] == this_depth + 1:
                return this_ptr
                
def is_matched_circ(str):
    acc = 0
    for x in str:
        if x == "(":
            acc += 1
        elif x == ")":
            acc -= 1
        elif acc < 0:
            return 0
        else:
            pass
    if acc > 0:
        return 0
    else:
        return 1
        
stack = []
falsy = [0, ""]
code = input()
insptr = 0
string = ""

stringMode = False

if is_matched_circ(code):
    while insptr != len(code):
        cmd = code[insptr]
        if stringMode == True:
            string += cmd
            if cmd == "\"":
                stringMode = False
        else:
            stack.append(string)
            string = ""
            if cmd == "\"":
                stringMode = True
            elif cmd == "i":
                stack.append(input("String: "))
            elif cmd == "I":
                n = stack.pop()
                if isinstance(n, str):
                    stack.append(n[::2])
                    stack.append(n[1::2])
            elif cmd == "=":
                a = stack.pop()
                b = stack.pop()
                stack.append(int(a == b))
            elif cmd == "b":
                n = stack.pop()
                if isinstance(n, int):
                    print(n, end = " ")
                else:
                    break
            elif cmd == "d":
                n = stack.pop()
                stack.extend([n] * 2)
            elif cmd == "C":    
                a = stack.pop()
                b = stack.pop()
                if isinstance(a, str) and isinstance(b, str):
                    stack.append(a + b)
                else:
                    break
            elif cmd == ",":
                a = stack.pop()
                if isinstance(a, str):
                    print(a)
                else:
                    pass
            elif cmd == "a":
                stack.append(int(input("Integer: ")))
            elif cmd == "(":
                n = stack.pop()
                if n not in falsy:
                    insptr = match_circ(code, insptr)
                else:
                    pass
            elif cmd == ")":
                break
            elif cmd.isdigit():
                stack.append(int(cmd))
            elif cmd == "+":
                a = stack.pop()
                b = stack.pop()
                if isinstance(a, int) and isinstance(b, int):
                    stack.append(a + b)
                else:
                    break
            elif cmd == "-":
                a = stack.pop()
                b = stack.pop()
                if isinstance(a, int) and isinstance(b, int):
                    stack.append(b - a)
                else:
                    break
            elif cmd == "*":
                a = stack.pop()
                b = stack.pop()
                if isinstance(a, int) and isinstance(b, int):
                    stack.append(a * b)
                else:
                    break
            elif cmd == "/":
                a = stack.pop()
                b = stack.pop()
                if isinstance(a, int) and isinstance(b, int):
                    stack.append(b // a)
                else:
                    break
            elif cmd == "%":
                a = stack.pop()
                b = stack.pop()
                if isinstance(a, int) and isinstance(b, int):
                    stack.append(b % a)
                else:
                    break
            elif cmd == "P":
                while True:
                    n = input("Character: ")
                    if len(n) == 1:
                        break
                stack.append(ord(n))
            elif cmd == "E":
                stack.pop()
            else:
                break
        insptr += 1
else:
    print("Invalid!")
