def printparser():
if token.startswith("print("):
        if token.startswith("print('"):
            print(token.split("print('")[1])
        elif token.startswith("print("):
            print(token.split("print(")[1].split(")")[0])
            if token.split("print(")[1].split(")")[0] in vars:
                print(vars[token.split("print(")[1].split(")")[0]])
        else:
            print("Invalid syntax on line " + str(line))