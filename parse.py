import sys

debug = True

# Define colour codes
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
RESET = '\033[0m'

code = []
with open(sys.argv[1], "r") as file:
  code = file.readlines()
code = [x.strip() for x in code]

# Define code (currently placeholder)
#code = ["var str test = hoi", "print(test)"]

# Make a var dictionairy
vars = {}

line = 0

def debug(Message):
    if debug:
        print(f"{BLUE}Debug: {YELLOW}" + Message + f"{RESET}")
    else:
        print("DEBUG DISABLED")

def error(Reason):
    print(f"{RED}Error: {RESET}" + Reason)
    #sys.exit(Reason)

def info(Message):
    print(f"{BLUE}Info: {YELLOW}" + Message + f"{RESET}")

# Make tokens from code
for token in code:
    line+=1
    # Basic print syntax    
    if token.startswith("print("):
        # If string
        if token.startswith("print('"):
            print(token.split("print('")[1].split("')")[0])
        elif token.startswith("print("):
            debug("variable name on line: " + str(line) + " is: " + token.split("print(")[1].split(")")[0])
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
            value = value
        elif vartype == "bool":
            if value == "True" or value == "False":
                value = eval(value)
            else: error("Incorrect syntax on line "+ str(line) + " bool can't be " + str(value))
        debug("var "+token.split(" ")[1]+" "+token.split(" = ")[1])
        vars[varname] = value


    else:
        if not token == "":
            error("invalid syntax on line " + str(line))
# Print debug vars
debug("vars: " + str(vars))
