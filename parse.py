import sys

code = []
with open(sys.argv[1], "r") as file:
  code = file.readlines()
code = [x.strip() for x in code]

# Define code (currently placeholder)
code = ["var str test = hoi", "print(test)"]

# Make a var dictionairy
vars = {}

line = 0

def error(Reason):
    print("Error: " + Reason)
    #sys.exit(Reason)

def info(Message):
    print("Info: " + Message)

# Make tokens from code
for token in code:
    line+=1
    # Basic print syntax    
    if token.startswith("print("):
        # If string
        if token.startswith("print('"):
            print(token.split("print('")[1].split("')")[0])
        elif token.startswith("print("):
            print("variable name on line: " + str(line) + " is: " + token.split("print(")[1].split(")")[0])
        # If variable
            if token.split("print(")[1].split(")")[0] in vars:
                print(vars[token.split("print(")[1].split(")")[0]])
            else:
                error("invalid syntax on line " + str(line) + ", variable " + token.split("print(")[1].split(")")[0] + " does not exist!!!! :(")
                
        else:
            error("invalid syntax on line " + str(line))



    # Basic variable syntax 
    elif token.startswith("var "):
        # Get the details of the variable (name, type, value)
        vartype = token.split(" ")[1]
        varname = token.split(" ")[2]
        value = token.split(" = ")[1]
        if value.endswith("\\n"):
            value.removesuffix("\\n")

        if vartype == "str":
            value = str(value)
        elif vartype == "int":
            value = str(value)
        elif vartype == "bool":
            if value == "true" or value == "false":
                value = eval(value)
            else: error("Incorrect syntax on line "+ line + "bool can't be " + str(value))
        print("var "+token.split(" ")[1]+" "+token.split(" = ")[1])
        vars[varname] = value


    else:
        error("invalid syntax on line " + str(line))
# Print debug vars
print("vars: " + str(vars))

if __name__ == "__name__":
    parse()