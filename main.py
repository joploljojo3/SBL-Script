from sys import argv
from os.path import isfile, exists

def env(data:str, STACK = []):
    MODE = 0 # 0 = default, 1 is literal, 2 is literint, 3 is comment, 4 is subscript
    LITERALBUFFER = ""
    SKIP = False
    LAYER = 0

    for char in data:
        match MODE:
            case 0:
                match char:
                    case '"': # Literal
                        MODE = 1
                    case "=": # Literal Int
                        MODE = 2
                    case '#': # Print top item
                        print(STACK[-1])
                    case '+': # Add
                        if len(STACK) < 2:
                            raise IndexError("STACK does not contain enough elements!")
                        if isinstance(STACK[-1], int) and isinstance(STACK[-2], int):
                            STACK.append(int(STACK.pop(-2) + STACK.pop(-1)))
                        else:
                            STACK.append("".join([str(STACK.pop(-1)) for i in range(2)]))
                    case '-': # Subtract
                        if len(STACK) < 2:
                            raise IndexError("STACK does not contain enough elements!")
                        if isinstance(STACK[-1], int) and isinstance(STACK[-2], int):
                            STACK.append(int(STACK.pop(-2) - STACK.pop(-1)))
                        else:
                            raise TypeError(f"STACK does not contain proper types.\nExpected: int int\n Got: {type(STACK[-2])}, {type(STACK[-1])}")
                    case '/': # Divide
                        if len(STACK) < 2:
                            raise IndexError("STACK does not contain enough elements!")
                        if isinstance(STACK[-1], int) and isinstance(STACK[-2], int):
                            STACK.append(int(STACK.pop(-2) // STACK.pop(-1)))
                        else:
                            raise TypeError(f"STACK does not contain proper types.\nExpected: int int\n Got: {type(STACK[-2])}, {type(STACK[-1])}")
                    case '*': # Multiply
                        if len(STACK) < 2:
                            raise IndexError("STACK does not contain enough elements!")
                        if isinstance(STACK[-1], int) and isinstance(STACK[-2], int):
                            STACK.append(int(STACK.pop(-2) * STACK.pop(-1)))
                        else:
                            raise TypeError(f"STACK does not contain proper types.\nExpected: int int\n Got: {type(STACK[-2])}, {type(STACK[-1])}")
                    case '0': # Remove
                        del STACK[-1]
                    case '&': # Duplicate
                        STACK.append(STACK[-1])
                    case '_': # Swap
                        STACK.append(STACK.pop(-2))
                    case '~': # Comment
                        MODE = 3
                        continue
                    case "(": # Subscript
                        LAYER += 1
                        MODE = 4
                        continue
                    case "$": # Execute
                        env(STACK.pop(-1), STACK)
                        continue
                    case "@": # Import
                        if len(STACK) < 2:
                            raise IndexError("STACK does not contain enough elements!")
                        targetFunction = STACK.pop(-1)
                        targetFile = STACK.pop(-1)
                        if isfile(targetFile):
                            with open(targetFile) as file:
                                for line in file.readlines():
                                    if line.startswith(f"{targetFunction}: "):
                                        STACK.append(f"{line.split(": ", 1)[1]}")
                        else:
                            raise FileNotFoundError("Target file could not be found!")
                    case "!": # Export
                        if len(STACK) < 2:
                            raise IndexError("STACK does not contain enough elements!")
                        targetData = STACK.pop(-1)
                        targetFile = STACK.pop(-1)
                        if exists(targetFile) and (not isfile(targetFile)):
                            raise FileExistsError("File already exists and is not of proper type")
                        else:
                            with open(targetFile, 'w') as file:
                                file.write(targetData)
            case 1: # Literal mode
                if (char == '"') and (not SKIP):
                    STACK.append(LITERALBUFFER)
                    LITERALBUFFER = ""
                    MODE = 0
                    continue
                if char == "\\":
                    SKIP = True
                    continue
                if SKIP:
                    SKIP = False
                LITERALBUFFER += char
                continue
            case 2: # Literal Integer Mode
                if (char == "=") and (not SKIP):
                    try:
                        intBUFFER = int(LITERALBUFFER)
                    except ValueError:
                        intBUFFER = str(LITERALBUFFER)
                        print(f"[WARNING] invalit literal for LITERINT with content: {LITERALBUFFER}")

                    STACK.append(intBUFFER)
                    LITERALBUFFER = ""
                    MODE = 0
                    continue
                if char == "\\":
                    SKIP = True
                    continue
                if SKIP:
                    SKIP = False
                LITERALBUFFER += char
                continue
            case 3: # Comment mode
                if SKIP:
                    SKIP = 0
                    continue
                if char == "\\":
                    SKIP = 1
                    continue
                if char == "~":
                    MODE = 0
                    continue
            case 4: # Subscript mode
                match char:
                    case "(":
                        LAYER += 1
                    case ")":
                        LAYER -= 1
                        if LAYER == 0:
                            STACK.append(LITERALBUFFER)
                            LITERALBUFFER = ""
                            MODE = 0
                            continue
                LITERALBUFFER += char
                            
    return STACK
                    

def main():
    if len(argv) < 2:
        raise RuntimeError("Incorrect arguments, expected <filename>")

    TARGETNAME = argv[1]

    if not isfile(TARGETNAME):
        TARGETNAME = f"{TARGETNAME}.sbl"
        if not isfile(TARGETNAME):
            raise FileNotFoundError(f"File {TARGETNAME} was missing")
    with open(TARGETNAME, 'r') as file:
        env(file.read())
            

if __name__ == "__main__":
    main()