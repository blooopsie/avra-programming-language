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

stack = []
code = input()
insptr = 0
while insptr != len(code):
    cmd = code[insptr]
    if cmd == "i":
        stack.append(input("String: "))
    elif cmd == "I":
        n = stack.pop()
        if isinstance(n, str):
            stack.append(n[::2])
            stack.append(n[1::2])
        else:
            break
    elif cmd == "=":
        a = stack.pop()
        b = stack.pop()
        stack.append(int(a == b))
    elif cmd == "b":
        n = stack.pop()
        if isinstance(n, int):
            print(n)
        else:
            break
    insptr += 1
