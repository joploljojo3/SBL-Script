# Stack Based Language

## About:
SBL (Stack Based Language) is a simple stack based scripting language i created in my free time for fun! It is in no means very useful, unique, or fast, but it was a valuable learning experience for me!

It's created using python, and does not use any external libraries aside from `sys.argv`, `os.path.isfile`, and `os.path.exists`.

## Docs:
SBL is written in a .sbl file. This file contains the code that is read and run by the interpreter. SBL currently supports 2 types: Strings and Integers.

Any unused characters and whitespace will be fully ignored.

### Characters:
- `"`: Literal String
- `#`: Print
- `\`: Skip
- `=`: Literal Integer
- `+`: Add
- `-`: Subtract
- `/`: Divide
- `*`: Multiply
- `0`: Remove
- `&`: Duplicate
- `_`: Swap
- `~`: Comment
- `(`: Subscript Start
- `)`: Subscript End
- `$`: Execute
- `@`: Import
- `!`: Export

### Literal String (`"`)
Encapsulates a literal string and adds it to the top of the stack.

Example:
```
"Hello, "
"World!"
```
Stack: `["Hello, ", "World!"]` (length: 2)

### Print (`#`)
Prints the top item on the stack.

Example:
```
"Hello, World!"#
```
Prints: `Hello, World!`
Stack: `["Hello, World!"]` (length: 1)

### Skip (`\`)
Skips the following character in most cases (exceptions will be noted when applicable).

Example:
```
"Hello, \"World\"!"#
```
Prints: `Hello, "World"!`
Stack: `["Hello, \"World\"!"]` (length: 1)

### Literal Integer (`=`)
Encapsulates a literal integer (whole number) and adds it to the top of the stack.

Example:
```
=1=
=2=
```
Stack: `[1, 2]` (length: 2)

### Add (`+`)
Adds the top two values together and removes them from the stack, then adds the result to the top. Works as an add with two integers, otherwise concatinates

Example:
```
=1= =2= + #

"Hello, " "World!" + #
```
Prints: `3` `Hello, World!`
Stack: `[3, "Hello, World!"]` (length: 2)

### Subtract (`-`)
Adds the top two values together and removes them from the stack, then adds the result on top. Only works with integers.

Example:
```
=7= =4= - #
```
Prints: `3`
Stack: `[3]` (length: 1)

### Divide (`/`)
Floor divides the top two values and removes them from the stack, then adds the result on top. Only works with integers. Always rounds the result down.

Example:
```
=8= =2= / #
```
Prints: `4`
Stack: `[4]` (length: 1)

### Multiply (`*`)
Multiplies the top two values and removes them from the stack, then adds the result on top. Only works with integers.

Example:
```
=5= =8= * #
```
Prints: `40`
Stack: `[40]` (length: 1)

### Remove (`0`)
Removes the top value from the stack.

Example:
```
=1= =2= =4= # 0 #
```
Prints: `4` `2`
Stack: `[1, 2]` (length: 2)

### Duplicate (`&`)
Duplicates the top item on the stack

Example:
```
"Hi!" & &
```
Stack: `["Hi!", "Hi!", "Hi!"]` (length: 3)

### Swap (`_`)
Swaps the top 2 items on the stack

Example:
```
=1= =2= _
```
Stack: `[2, 1]` (length: 2)

### Comment (`~`)
Encapsulates any comment. only stops once it reaches a second, unskipped `~`

Example:
```
=1= ~Hello, I am a comment! this: =2= will not work!~ =5= + #
```
Prints: `6`
Stack: `[6]` (length: 1)

### Subscript (`(`/`)`)
Defines a script within the script. Any code within this and subsequent subscripts will not be immediately executed, but will instead be added to the stack as a string. Although string literals can also be used, subscripts allow for string literals and recursive subscripts inside.

Skip (`\`) will not skip any characters during subscript definition, but will only work during execution (See: Execute (`$`))

Example:
```
=1= (=2= =3=+) #
```
Prints: `=2= =3=+`
Stack: `[1, "=2= =3=+"]` (length: 2)

### Execute (`$`)
Executes the top value on the stack as code. Subscripts or literal strings can be used to define code. The code runs using the same stack as the main script.

Example:
```
=1= =2= (+ =3= *) $ #
```
Prints: `9`
Stack: `[9]` (length: 1)

### Import (`@`)
Imports code from another file as a string. code can be defined using the following syntax: `<Identifier>: <Code>`. Import takes the top element as the identifier, and the second top element as the file name.

Example:

Funcs.sbl:
```
MyValues: =4= =5= + "Names and Values" 
```

Main.sbl:
```
"Funcs.sbl" "MyValues" @ $
```
Stack: ```[9, "Names and Values"]` (length: 2)

### Export (`!`)
Exports the first value on the stack to an external file defined by the second value on the stack.

Example:
```
"Data.txt" "THISISMYDATA" !
```
Data.txt: `THISISMYDATA`