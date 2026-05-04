# concepts.py — Comprehensive programming concepts for all 6 languages
# Format per concept: Definition, Syntax, How it works, When to use, Example

CONCEPTS = {

# ════════════════════════════════════════════════════════════════════════════
# PYTHON
# ════════════════════════════════════════════════════════════════════════════
"python": {

"for loop": """📌 Definition
A for loop repeats a block of code for each item in a sequence.

📝 Syntax
for variable in sequence:
    # code

⚙️ How it works
- Takes each item from the sequence one by one.
- The variable holds the current item each time.
- Stops automatically when all items are done.

✅ When to use
- When you know how many times to repeat.
- Looping through lists, strings, or ranges.

💡 Example
for i in range(1, 6):
    print(i)

Output:
1
2
3
4
5""",

"while loop": """📌 Definition
A while loop repeats a block of code as long as a condition is True.

📝 Syntax
while condition:
    # code

⚙️ How it works
- Checks condition before each iteration.
- If True → runs the block.
- If False → stops.

✅ When to use
- When you don't know how many times to repeat.
- Waiting for user input or a condition to change.

💡 Example
n = 1
while n <= 5:
    print(n)
    n += 1

Output:
1 2 3 4 5""",

"if else": """📌 Definition
if-else checks a condition and runs different code based on True or False.

📝 Syntax
if condition:
    # runs if True
elif another_condition:
    # runs if first False and this True
else:
    # runs if all False

⚙️ How it works
- Checks if condition top to bottom.
- Runs the first matching block only.

✅ When to use
- Any decision-making in your program.

💡 Example
n = 10
if n > 0:
    print("Positive")
elif n < 0:
    print("Negative")
else:
    print("Zero")

Output:
Positive""",

"break": """📌 Definition
break immediately exits a loop before it finishes.

📝 Syntax
for/while ...:
    if condition:
        break

⚙️ How it works
- When Python hits break, it exits the loop immediately.
- Code after the loop continues normally.

✅ When to use
- When you find what you're looking for and don't need to continue.

💡 Example
for i in range(1, 10):
    if i == 5:
        break
    print(i)

Output:
1 2 3 4""",

"continue": """📌 Definition
continue skips the rest of the current iteration and moves to the next one.

📝 Syntax
for/while ...:
    if condition:
        continue

⚙️ How it works
- Skips remaining code in current iteration.
- Loop continues with the next item.

✅ When to use
- When you want to skip certain values in a loop.

💡 Example
for i in range(1, 6):
    if i == 3:
        continue
    print(i)

Output:
1 2 4 5""",

"function": """📌 Definition
A function is a reusable block of code that performs a specific task.

📝 Syntax
def function_name(parameters):
    # code
    return value

⚙️ How it works
- def defines the function.
- Call it by name to run it.
- Parameters are inputs. return sends back a result.

✅ When to use
- When you need to reuse the same code multiple times.

💡 Example
def add(a, b):
    return a + b

print(add(3, 5))

Output:
8""",

"lambda": """📌 Definition
A lambda is a small anonymous function written in one line.

📝 Syntax
lambda parameters: expression

⚙️ How it works
- No def keyword, no name, no return statement.
- The expression is automatically returned.

✅ When to use
- Short, simple functions used once (e.g. with map, filter, sort).

💡 Example
square = lambda x: x * x
print(square(4))

Output:
16""",

"recursion": """📌 Definition
Recursion is when a function calls itself to solve a smaller version of the same problem.

📝 Syntax
def function(n):
    if base_case:
        return result
    return function(smaller_n)

⚙️ How it works
- Function keeps calling itself with smaller input.
- Base case stops the recursion.

✅ When to use
- Factorial, Fibonacci, tree traversal.

💡 Example
def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n - 1)

print(factorial(5))

Output:
120""",

"list": """📌 Definition
A list is an ordered, changeable collection of items.

📝 Syntax
my_list = [item1, item2, item3]
my_list.append(item)
my_list[0]  # access by index

⚙️ How it works
- Items stored in order, index starts at 0.
- Can add, remove, or change items.

✅ When to use
- Storing multiple values in one variable.

💡 Example
fruits = ["apple", "banana", "cherry"]
fruits.append("mango")
print(fruits)
print(fruits[0])

Output:
['apple', 'banana', 'cherry', 'mango']
apple""",

"tuple": """📌 Definition
A tuple is an ordered, unchangeable (immutable) collection of items.

📝 Syntax
my_tuple = (item1, item2, item3)

⚙️ How it works
- Like a list but cannot be modified after creation.
- Access by index.

✅ When to use
- When data should not change (coordinates, RGB values, days of week).

💡 Example
point = (10, 20)
print(point[0], point[1])

Output:
10 20""",

"set": """📌 Definition
A set is an unordered collection of unique items (no duplicates).

📝 Syntax
my_set = {item1, item2, item3}
my_set.add(item)

⚙️ How it works
- Automatically removes duplicates.
- No index — unordered.

✅ When to use
- Removing duplicates, checking membership, set operations.

💡 Example
nums = {1, 2, 2, 3, 3, 4}
print(nums)

Output:
{1, 2, 3, 4}""",

"dictionary": """📌 Definition
A dictionary stores data as key-value pairs.

📝 Syntax
my_dict = {"key": value}
my_dict["key"]  # access value

⚙️ How it works
- Each key maps to a value.
- Keys must be unique.

✅ When to use
- When data has labels (name→value pairs).

💡 Example
student = {"name": "Alice", "age": 20}
print(student["name"])

Output:
Alice""",

"list comprehension": """📌 Definition
List comprehension creates a new list in a single line using a for loop.

📝 Syntax
new_list = [expression for item in iterable if condition]

⚙️ How it works
- Loops through iterable, applies expression, optionally filters.
- Returns a new list.

✅ When to use
- Creating lists from existing data in a concise way.

💡 Example
squares = [x**2 for x in range(1, 6)]
print(squares)

Output:
[1, 4, 9, 16, 25]""",

"class": """📌 Definition
A class is a blueprint for creating objects with shared attributes and methods.

📝 Syntax
class ClassName:
    def __init__(self, param):
        self.param = param
    def method(self):
        return self.param

⚙️ How it works
- __init__ runs when object is created.
- self refers to the current object.

✅ When to use
- Modelling real-world things (Student, Car, BankAccount).

💡 Example
class Dog:
    def __init__(self, name):
        self.name = name
    def bark(self):
        print(self.name + " says Woof!")

d = Dog("Rex")
d.bark()

Output:
Rex says Woof!""",

"inheritance": """📌 Definition
Inheritance lets a child class reuse attributes and methods from a parent class.

📝 Syntax
class Child(Parent):
    def __init__(self):
        super().__init__()

⚙️ How it works
- Child class gets all parent methods automatically.
- Can override parent methods.
- super() calls the parent's method.

✅ When to use
- When classes share common behaviour (Animal → Dog, Cat).

💡 Example
class Animal:
    def speak(self):
        print("Some sound")

class Dog(Animal):
    def speak(self):
        print("Woof!")

d = Dog()
d.speak()

Output:
Woof!""",

"exception handling": """📌 Definition
Exception handling catches errors so the program doesn't crash.

📝 Syntax
try:
    # risky code
except ErrorType:
    # handle error
finally:
    # always runs

⚙️ How it works
- try runs the code.
- except catches specific errors.
- finally always runs (cleanup).

✅ When to use
- File operations, user input, network calls.

💡 Example
try:
    x = int(input("Enter number: "))
    print(10 / x)
except ZeroDivisionError:
    print("Cannot divide by zero")
except ValueError:
    print("Invalid input")""",

"file handling": """📌 Definition
File handling lets you read from and write to files on disk.

📝 Syntax
with open("file.txt", "r") as f:
    content = f.read()

with open("file.txt", "w") as f:
    f.write("Hello")

⚙️ How it works
- "r" = read, "w" = write, "a" = append.
- with automatically closes the file.

✅ When to use
- Saving data, reading config files, logging.

💡 Example
with open("test.txt", "w") as f:
    f.write("Hello World")

with open("test.txt", "r") as f:
    print(f.read())

Output:
Hello World""",

"import": """📌 Definition
import loads a module (library) so you can use its functions.

📝 Syntax
import module_name
from module_name import function
import module_name as alias

⚙️ How it works
- Python finds the module and loads it.
- You can then use its functions and classes.

✅ When to use
- Using built-in or third-party libraries.

💡 Example
import math
print(math.sqrt(16))
print(math.pi)

Output:
4.0
3.141592653589793""",

"string methods": """📌 Definition
String methods are built-in functions that perform operations on strings.

📝 Syntax
s.upper()    # UPPERCASE
s.lower()    # lowercase
s.strip()    # remove whitespace
s.split(",") # split into list
s.replace("a","b") # replace
s.find("x")  # find index
len(s)       # length

⚙️ How it works
- Called on a string variable using dot notation.
- Return new strings (strings are immutable).

✅ When to use
- Text processing, validation, formatting.

💡 Example
s = "  Hello World  "
print(s.strip())
print(s.strip().upper())
print(s.strip().split(" "))

Output:
Hello World
HELLO WORLD
['Hello', 'World']""",

"range": """📌 Definition
range() generates a sequence of numbers.

📝 Syntax
range(stop)
range(start, stop)
range(start, stop, step)

⚙️ How it works
- range(5) → 0,1,2,3,4
- range(1,6) → 1,2,3,4,5
- range(0,10,2) → 0,2,4,6,8

✅ When to use
- Controlling loop iterations.

💡 Example
for i in range(0, 10, 2):
    print(i, end=" ")

Output:
0 2 4 6 8""",

"type conversion": """📌 Definition
Type conversion changes a value from one data type to another.

📝 Syntax
int("5")    # string to integer
float("3.14") # string to float
str(42)     # number to string
bool(0)     # to boolean
list("abc") # to list

⚙️ How it works
- Python converts the value to the target type.
- Raises ValueError if conversion is impossible.

✅ When to use
- Processing user input (always a string), calculations, formatting.

💡 Example
x = input("Enter a number: ")  # x is string
n = int(x)                      # convert to int
print(n + 10)

Output (if user enters 5):
15""",

"operators": """📌 Definition
Operators perform operations on values and variables.

📝 Syntax
Arithmetic: + - * / // % **
Comparison: == != > < >= <=
Logical:    and or not
Assignment: = += -= *= /=

⚙️ How it works
- Arithmetic: math operations.
- Comparison: returns True or False.
- Logical: combines conditions.

✅ When to use
- Calculations, conditions, updating variables.

💡 Example
a, b = 10, 3
print(a + b)   # 13
print(a // b)  # 3 (floor division)
print(a % b)   # 1 (remainder)
print(a > b)   # True
print(a > 5 and b < 5)  # True

Output:
13
3
1
True
True""",

"global local scope": """📌 Definition
Scope determines where a variable can be accessed. Local = inside function. Global = outside.

📝 Syntax
x = 10  # global

def func():
    y = 5   # local
    global x
    x = 20  # modify global

⚙️ How it works
- Local variables exist only inside their function.
- global keyword lets you modify a global variable inside a function.

✅ When to use
- Understanding variable visibility and avoiding bugs.

💡 Example
count = 0

def increment():
    global count
    count += 1

increment()
increment()
print(count)

Output:
2""",

"map filter": """📌 Definition
map() applies a function to every item in a list. filter() keeps items that match a condition.

📝 Syntax
map(function, iterable)
filter(function, iterable)

⚙️ How it works
- map: transforms each item.
- filter: keeps items where function returns True.

✅ When to use
- Processing lists without writing explicit loops.

💡 Example
nums = [1, 2, 3, 4, 5]
squares = list(map(lambda x: x**2, nums))
evens = list(filter(lambda x: x % 2 == 0, nums))
print(squares)
print(evens)

Output:
[1, 4, 9, 16, 25]
[2, 4]""",

"enumerate": """📌 Definition
enumerate() adds a counter to an iterable, giving both index and value.

📝 Syntax
for index, value in enumerate(iterable):

⚙️ How it works
- Returns pairs of (index, item) for each item.

✅ When to use
- When you need both the position and value while looping.

💡 Example
fruits = ["apple", "banana", "cherry"]
for i, fruit in enumerate(fruits):
    print(i, fruit)

Output:
0 apple
1 banana
2 cherry""",

"zip": """📌 Definition
zip() combines two or more iterables into pairs.

📝 Syntax
for a, b in zip(list1, list2):

⚙️ How it works
- Pairs up items at the same position.
- Stops at the shortest iterable.

✅ When to use
- Combining related lists together.

💡 Example
names = ["Alice", "Bob", "Carol"]
scores = [90, 85, 92]
for name, score in zip(names, scores):
    print(name, ":", score)

Output:
Alice : 90
Bob : 85
Carol : 92""",

},  # end python

# ════════════════════════════════════════════════════════════════════════════
# JAVA
# ════════════════════════════════════════════════════════════════════════════
"java": {

"for loop": """📌 Definition
A for loop repeats code a fixed number of times.

📝 Syntax
for (initialization; condition; update) {
    // code
}

⚙️ How it works
- Initialization runs once at start.
- Condition checked before each iteration.
- Update runs after each iteration.

✅ When to use
- When you know exactly how many times to repeat.

💡 Example
for (int i = 1; i <= 5; i++) {
    System.out.println(i);
}

Output:
1 2 3 4 5""",

"while loop": """📌 Definition
A while loop repeats as long as a condition is True.

📝 Syntax
while (condition) {
    // code
}

⚙️ How it works
- Checks condition before each run.
- Stops when condition becomes false.

✅ When to use
- When number of iterations is unknown.

💡 Example
int n = 1;
while (n <= 5) {
    System.out.println(n);
    n++;
}

Output:
1 2 3 4 5""",

"do while loop": """📌 Definition
A do-while loop runs the code at least once, then checks the condition.

📝 Syntax
do {
    // code
} while (condition);

⚙️ How it works
- Runs the block first, then checks condition.
- Guaranteed to run at least once.

✅ When to use
- Menu-driven programs, input validation.

💡 Example
int n = 1;
do {
    System.out.println(n);
    n++;
} while (n <= 3);

Output:
1 2 3""",

"for each loop": """📌 Definition
The for-each loop iterates over each element in an array or collection.

📝 Syntax
for (dataType item : array) {
    // code
}

⚙️ How it works
- Automatically goes through each element.
- No index needed.

✅ When to use
- When you need every element but not the index.

💡 Example
int[] nums = {10, 20, 30};
for (int n : nums) {
    System.out.println(n);
}

Output:
10 20 30""",

"if else": """📌 Definition
if-else makes decisions based on conditions.

📝 Syntax
if (condition) {
    // true
} else if (other) {
    // other
} else {
    // default
}

⚙️ How it works
- Checks conditions top to bottom.
- Runs first matching block.

✅ When to use
- Any decision-making logic.

💡 Example
int n = 10;
if (n > 0) {
    System.out.println("Positive");
} else if (n < 0) {
    System.out.println("Negative");
} else {
    System.out.println("Zero");
}

Output:
Positive""",

"switch": """📌 Definition
switch checks a variable against multiple values and runs the matching case.

📝 Syntax
switch (variable) {
    case value1: code; break;
    case value2: code; break;
    default: code;
}

⚙️ How it works
- Compares variable to each case.
- break stops fall-through.
- default runs if no case matches.

✅ When to use
- Menu options, operator selection, day/month names.

💡 Example
char op = '+';
switch (op) {
    case '+': System.out.println("Add"); break;
    case '-': System.out.println("Subtract"); break;
    default: System.out.println("Unknown");
}

Output:
Add""",

"array": """📌 Definition
An array stores multiple values of the same type in a fixed-size container.

📝 Syntax
int[] arr = new int[5];
int[] arr = {1, 2, 3, 4, 5};

⚙️ How it works
- Elements accessed by index (starts at 0).
- Size is fixed once created.

✅ When to use
- Storing a fixed collection of same-type values.

💡 Example
int[] nums = {10, 20, 30, 40, 50};
for (int n : nums) {
    System.out.print(n + " ");
}

Output:
10 20 30 40 50""",

"arraylist": """📌 Definition
ArrayList is a dynamic array that can grow or shrink in size.

📝 Syntax
ArrayList<Type> list = new ArrayList<>();
list.add(item);
list.get(index);
list.remove(index);
list.size();

⚙️ How it works
- Unlike arrays, size is not fixed.
- Part of java.util package.

✅ When to use
- When you don't know the size in advance.

💡 Example
import java.util.ArrayList;
ArrayList<String> names = new ArrayList<>();
names.add("Alice");
names.add("Bob");
System.out.println(names);

Output:
[Alice, Bob]""",

"class": """📌 Definition
A class is a blueprint for creating objects with fields and methods.

📝 Syntax
public class ClassName {
    // fields
    ClassName(params) { } // constructor
    void method() { }
}

⚙️ How it works
- Objects created using new keyword.
- Each object has its own copy of fields.

✅ When to use
- Modelling real-world entities.

💡 Example
public class Dog {
    String name;
    Dog(String name) { this.name = name; }
    void bark() { System.out.println(name + " says Woof!"); }
}
// Dog d = new Dog("Rex"); d.bark();

Output:
Rex says Woof!""",

"inheritance": """📌 Definition
Inheritance lets a child class reuse code from a parent class.

📝 Syntax
class Child extends Parent {
    // additional code
}

⚙️ How it works
- Child gets all public/protected methods of parent.
- Use super() to call parent constructor.
- Can override parent methods.

✅ When to use
- When classes share common behaviour.

💡 Example
class Animal {
    void speak() { System.out.println("Some sound"); }
}
class Dog extends Animal {
    void speak() { System.out.println("Woof!"); }
}
// Dog d = new Dog(); d.speak();

Output:
Woof!""",

"interface": """📌 Definition
An interface defines a contract — a set of methods a class must implement.

📝 Syntax
interface InterfaceName {
    void method();
}
class MyClass implements InterfaceName {
    public void method() { }
}

⚙️ How it works
- Interface has method signatures only (no body).
- Class must implement all methods.

✅ When to use
- Defining common behaviour across unrelated classes.

💡 Example
interface Shape {
    double area();
}
class Circle implements Shape {
    double r;
    Circle(double r) { this.r = r; }
    public double area() { return Math.PI * r * r; }
}""",

"exception handling": """📌 Definition
Exception handling catches runtime errors so the program doesn't crash.

📝 Syntax
try {
    // risky code
} catch (ExceptionType e) {
    // handle error
} finally {
    // always runs
}

⚙️ How it works
- try runs the code.
- catch handles specific exceptions.
- finally always runs.

✅ When to use
- File I/O, user input, network operations.

💡 Example
try {
    int result = 10 / 0;
} catch (ArithmeticException e) {
    System.out.println("Cannot divide by zero");
} finally {
    System.out.println("Done");
}

Output:
Cannot divide by zero
Done""",

"access modifiers": """📌 Definition
Access modifiers control the visibility of classes, methods, and fields.

📝 Syntax
public    → accessible everywhere
private   → accessible only within the class
protected → accessible within class and subclasses
(default) → accessible within the same package

⚙️ How it works
- Placed before the data type or class name.

✅ When to use
- Encapsulation — hiding internal details.

💡 Example
public class Person {
    private String name;  // only accessible inside Person
    public String getName() { return name; }
    public void setName(String n) { name = n; }
}""",

"string methods": """📌 Definition
String methods perform operations on String objects.

📝 Syntax
s.length()
s.charAt(index)
s.substring(start, end)
s.toUpperCase()
s.toLowerCase()
s.contains("text")
s.replace("a","b")
s.equals("other")
s.trim()

⚙️ How it works
- Called on String variable using dot notation.
- Strings are immutable — methods return new strings.

✅ When to use
- Text processing, validation, comparison.

💡 Example
String s = "Hello World";
System.out.println(s.length());
System.out.println(s.toUpperCase());
System.out.println(s.substring(0, 5));

Output:
11
HELLO WORLD
Hello""",

"scanner input": """📌 Definition
Scanner reads user input from the keyboard.

📝 Syntax
import java.util.Scanner;
Scanner sc = new Scanner(System.in);
int n = sc.nextInt();
String s = sc.next();
double d = sc.nextDouble();

⚙️ How it works
- Creates a Scanner connected to System.in (keyboard).
- nextInt(), nextDouble(), next() read different types.

✅ When to use
- Any program that needs user input.

💡 Example
import java.util.Scanner;
Scanner sc = new Scanner(System.in);
System.out.print("Enter your name: ");
String name = sc.next();
System.out.println("Hello, " + name);""",

"math class": """📌 Definition
The Math class provides mathematical functions.

📝 Syntax
Math.sqrt(n)   // square root
Math.pow(a,b)  // a to the power b
Math.abs(n)    // absolute value
Math.max(a,b)  // larger of two
Math.min(a,b)  // smaller of two
Math.round(n)  // round to nearest int
Math.PI        // value of pi

⚙️ How it works
- Static methods — call directly on Math class.

✅ When to use
- Mathematical calculations.

💡 Example
System.out.println(Math.sqrt(16));
System.out.println(Math.pow(2, 8));
System.out.println(Math.max(10, 20));

Output:
4.0
256.0
20""",

},  # end java

# ════════════════════════════════════════════════════════════════════════════
# JAVASCRIPT
# ════════════════════════════════════════════════════════════════════════════
"javascript": {

"var let const": """📌 Definition
var, let, and const are ways to declare variables in JavaScript.

📝 Syntax
var x = 10;    // function-scoped, can re-declare
let y = 20;    // block-scoped, can reassign
const z = 30;  // block-scoped, cannot reassign

⚙️ How it works
- var: old way, function scope, can cause bugs.
- let: modern, block scope, reassignable.
- const: block scope, value cannot change.

✅ When to use
- Use const by default. Use let when value changes. Avoid var.

💡 Example
const name = "Alice";
let age = 20;
age = 21;
console.log(name, age);

Output:
Alice 21""",

"for loop": """📌 Definition
A for loop repeats code a set number of times.

📝 Syntax
for (let i = 0; i < n; i++) {
    // code
}

⚙️ How it works
- Initializes counter, checks condition, updates each iteration.

✅ When to use
- Iterating arrays, repeating tasks a known number of times.

💡 Example
for (let i = 1; i <= 5; i++) {
    console.log(i);
}

Output:
1 2 3 4 5""",

"while loop": """📌 Definition
A while loop repeats as long as a condition is true.

📝 Syntax
while (condition) {
    // code
}

⚙️ How it works
- Checks condition before each iteration.

✅ When to use
- When number of iterations is unknown.

💡 Example
let n = 1;
while (n <= 5) {
    console.log(n);
    n++;
}

Output:
1 2 3 4 5""",

"for of": """📌 Definition
for-of loops over the values of an iterable (array, string).

📝 Syntax
for (const item of iterable) {
    // code
}

⚙️ How it works
- Gets each value directly, no index needed.

✅ When to use
- Looping through arrays or strings when you don't need the index.

💡 Example
const fruits = ["apple", "banana", "cherry"];
for (const fruit of fruits) {
    console.log(fruit);
}

Output:
apple
banana
cherry""",

"for in": """📌 Definition
for-in loops over the keys (property names) of an object.

📝 Syntax
for (const key in object) {
    // code
}

⚙️ How it works
- Gives each key of the object.
- Use object[key] to get the value.

✅ When to use
- Iterating over object properties.

💡 Example
const person = {name: "Alice", age: 20};
for (const key in person) {
    console.log(key + ": " + person[key]);
}

Output:
name: Alice
age: 20""",

"if else": """📌 Definition
if-else runs different code based on a condition.

📝 Syntax
if (condition) { }
else if (other) { }
else { }

⚙️ How it works
- Checks conditions top to bottom, runs first match.

✅ When to use
- Decision making in your program.

💡 Example
let n = 10;
if (n > 0) console.log("Positive");
else if (n < 0) console.log("Negative");
else console.log("Zero");

Output:
Positive""",

"switch": """📌 Definition
switch checks a value against multiple cases.

📝 Syntax
switch (value) {
    case x: code; break;
    default: code;
}

⚙️ How it works
- Matches value to case, runs that block.
- break prevents fall-through.

✅ When to use
- Multiple fixed options (menu, day names).

💡 Example
const day = 1;
switch(day) {
    case 1: console.log("Monday"); break;
    case 2: console.log("Tuesday"); break;
    default: console.log("Other");
}

Output:
Monday""",

"function": """📌 Definition
A function is a reusable block of code.

📝 Syntax
function name(params) { return value; }
const name = function(params) { return value; };

⚙️ How it works
- Defined once, called many times.
- return sends back a result.

✅ When to use
- Any reusable logic.

💡 Example
function add(a, b) {
    return a + b;
}
console.log(add(3, 5));

Output:
8""",

"arrow function": """📌 Definition
An arrow function is a shorter way to write a function.

📝 Syntax
const name = (params) => expression;
const name = (params) => { return value; };

⚙️ How it works
- Shorter syntax than regular functions.
- No own this binding.

✅ When to use
- Short functions, callbacks, array methods.

💡 Example
const square = x => x * x;
console.log(square(5));

Output:
25""",

"array methods": """📌 Definition
Array methods are built-in functions for working with arrays.

📝 Syntax
arr.push(item)      // add to end
arr.pop()           // remove from end
arr.map(fn)         // transform each item
arr.filter(fn)      // keep matching items
arr.find(fn)        // find first match
arr.forEach(fn)     // loop through
arr.reduce(fn, init)// reduce to single value
arr.includes(item)  // check if exists
arr.length          // number of items

⚙️ How it works
- Called on array variable using dot notation.

✅ When to use
- Processing, transforming, searching arrays.

💡 Example
const nums = [1, 2, 3, 4, 5];
const evens = nums.filter(n => n % 2 === 0);
const doubled = nums.map(n => n * 2);
console.log(evens);
console.log(doubled);

Output:
[2, 4]
[2, 4, 6, 8, 10]""",

"object": """📌 Definition
An object stores data as key-value pairs (properties).

📝 Syntax
const obj = {
    key: value,
    method() { }
};

⚙️ How it works
- Access properties with dot notation or bracket notation.
- Methods are functions stored as properties.

✅ When to use
- Grouping related data together.

💡 Example
const person = {
    name: "Alice",
    age: 20,
    greet() { console.log("Hi, I'm " + this.name); }
};
console.log(person.name);
person.greet();

Output:
Alice
Hi, I'm Alice""",

"class": """📌 Definition
A class is a blueprint for creating objects.

📝 Syntax
class ClassName {
    constructor(params) { }
    method() { }
}

⚙️ How it works
- constructor runs when object is created with new.
- Methods defined inside class body.

✅ When to use
- Object-oriented programming in JavaScript.

💡 Example
class Dog {
    constructor(name) { this.name = name; }
    bark() { console.log(this.name + " says Woof!"); }
}
const d = new Dog("Rex");
d.bark();

Output:
Rex says Woof!""",

"dom manipulation": """📌 Definition
DOM manipulation lets JavaScript read and change HTML elements on the page.

📝 Syntax
document.getElementById("id")
document.querySelector(".class")
element.innerHTML = "content"
element.textContent = "text"
element.style.color = "red"
element.classList.add("class")
element.addEventListener("click", fn)

⚙️ How it works
- Browser creates a DOM tree from HTML.
- JS finds elements and changes them.

✅ When to use
- Making web pages interactive.

💡 Example
// HTML: <p id="msg">Hello</p>
document.getElementById("msg").textContent = "World";
// Page now shows: World""",

"events": """📌 Definition
Events are actions that happen in the browser (click, keypress, submit).

📝 Syntax
element.addEventListener("event", function);

Common events:
click, dblclick, mouseover, mouseout
keydown, keyup, keypress
submit, change, input, focus, blur
load, resize, scroll

⚙️ How it works
- addEventListener attaches a function to run when event fires.

✅ When to use
- Responding to user interactions.

💡 Example
document.getElementById("btn").addEventListener("click", function() {
    alert("Button clicked!");
});""",

"promise": """📌 Definition
A Promise represents a value that will be available in the future.

📝 Syntax
const p = new Promise((resolve, reject) => {
    // async work
    resolve(value);  // success
    reject(error);   // failure
});
p.then(result => ...).catch(err => ...);

⚙️ How it works
- Pending → Fulfilled (resolve) or Rejected (reject).
- .then() handles success, .catch() handles error.

✅ When to use
- API calls, file reading, any async task.

💡 Example
fetch("https://api.example.com/data")
    .then(res => res.json())
    .then(data => console.log(data))
    .catch(err => console.log("Error:", err));""",

"async await": """📌 Definition
async/await makes asynchronous code look and behave like synchronous code.

📝 Syntax
async function name() {
    const result = await promise;
}

⚙️ How it works
- async marks a function as asynchronous.
- await pauses execution until the promise resolves.

✅ When to use
- Cleaner alternative to .then() chains.

💡 Example
async function getData() {
    const res = await fetch("https://api.example.com/data");
    const data = await res.json();
    console.log(data);
}
getData();""",

"json": """📌 Definition
JSON (JavaScript Object Notation) is a format for storing and exchanging data.

📝 Syntax
JSON.stringify(object)  // object → JSON string
JSON.parse(string)      // JSON string → object

⚙️ How it works
- JSON looks like a JS object but is a string.
- Used to send data between server and browser.

✅ When to use
- API responses, localStorage, data exchange.

💡 Example
const person = {name: "Alice", age: 20};
const json = JSON.stringify(person);
console.log(json);
const obj = JSON.parse(json);
console.log(obj.name);

Output:
{"name":"Alice","age":20}
Alice""",

"localstorage": """📌 Definition
localStorage stores data in the browser that persists after the page is closed.

📝 Syntax
localStorage.setItem("key", "value")
localStorage.getItem("key")
localStorage.removeItem("key")
localStorage.clear()

⚙️ How it works
- Data stored as strings.
- Persists until manually cleared.

✅ When to use
- Saving user preferences, theme, login state.

💡 Example
localStorage.setItem("theme", "dark");
const theme = localStorage.getItem("theme");
console.log(theme);

Output:
dark""",

"template literals": """📌 Definition
Template literals allow embedding expressions inside strings using backticks.

📝 Syntax
`text ${expression} text`

⚙️ How it works
- Use backticks instead of quotes.
- ${} embeds any JavaScript expression.
- Supports multi-line strings.

✅ When to use
- Building strings with variables, multi-line text.

💡 Example
const name = "Alice";
const age = 20;
console.log(`My name is ${name} and I am ${age} years old.`);

Output:
My name is Alice and I am 20 years old.""",

"destructuring": """📌 Definition
Destructuring extracts values from arrays or objects into variables.

📝 Syntax
const [a, b] = array;
const {key1, key2} = object;

⚙️ How it works
- Array destructuring: matches by position.
- Object destructuring: matches by key name.

✅ When to use
- Extracting multiple values cleanly.

💡 Example
const [x, y] = [10, 20];
const {name, age} = {name: "Alice", age: 20};
console.log(x, y);
console.log(name, age);

Output:
10 20
Alice 20""",

"error handling": """📌 Definition
try-catch handles errors so the program doesn't crash.

📝 Syntax
try {
    // risky code
} catch (error) {
    console.log(error.message);
} finally {
    // always runs
}

⚙️ How it works
- try runs the code.
- catch receives the error object.
- finally always runs.

✅ When to use
- API calls, JSON parsing, any operation that can fail.

💡 Example
try {
    const data = JSON.parse("invalid json");
} catch (e) {
    console.log("Error:", e.message);
}

Output:
Error: Unexpected token i in JSON at position 0""",

},  # end javascript

# ════════════════════════════════════════════════════════════════════════════
# HTML
# ════════════════════════════════════════════════════════════════════════════
"html": {

"basic structure": """📌 Definition
Every HTML page has a standard structure with DOCTYPE, html, head, and body.

📝 Syntax
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Page Title</title>
</head>
<body>
    <!-- content here -->
</body>
</html>

⚙️ How it works
- DOCTYPE tells browser this is HTML5.
- head contains metadata (not visible).
- body contains visible content.

✅ When to use
- Every HTML file must start with this structure.

💡 Example
<!DOCTYPE html>
<html>
<head><title>My Page</title></head>
<body>
    <h1>Hello World</h1>
</body>
</html>""",

"headings": """📌 Definition
Heading tags (h1-h6) define titles and subtitles on a page.

📝 Syntax
<h1>Main Heading</h1>
<h2>Sub Heading</h2>
<h3>Sub-sub Heading</h3>
... up to <h6>

⚙️ How it works
- h1 is the largest and most important.
- h6 is the smallest.
- Only one h1 per page (best practice).

✅ When to use
- Page titles, section headings, article titles.

💡 Example
<h1>Welcome to My Website</h1>
<h2>About Me</h2>
<h3>My Hobbies</h3>""",

"paragraph": """📌 Definition
The <p> tag defines a paragraph of text.

📝 Syntax
<p>Your text here.</p>

⚙️ How it works
- Adds space above and below the text automatically.
- Block-level element (takes full width).

✅ When to use
- Any block of text content.

💡 Example
<p>This is the first paragraph.</p>
<p>This is the second paragraph.</p>""",

"links": """📌 Definition
The <a> tag creates a hyperlink to another page or resource.

📝 Syntax
<a href="url">Link Text</a>
<a href="url" target="_blank">Open in new tab</a>
<a href="mailto:email@example.com">Email</a>
<a href="#section-id">Jump to section</a>

⚙️ How it works
- href = destination URL.
- target="_blank" opens in new tab.

✅ When to use
- Navigation, external links, email links, page anchors.

💡 Example
<a href="https://www.google.com" target="_blank">Visit Google</a>""",

"images": """📌 Definition
The <img> tag displays an image on the page.

📝 Syntax
<img src="image.jpg" alt="Description" width="300" height="200">

⚙️ How it works
- src = path to image file.
- alt = text shown if image fails to load (also for accessibility).
- Self-closing tag (no closing tag needed).

✅ When to use
- Displaying photos, icons, logos.

💡 Example
<img src="photo.jpg" alt="A beautiful sunset" width="400">""",

"lists": """📌 Definition
HTML has ordered lists (numbered) and unordered lists (bullet points).

📝 Syntax
<ul>  <!-- unordered (bullets) -->
    <li>Item</li>
</ul>

<ol>  <!-- ordered (numbers) -->
    <li>First</li>
    <li>Second</li>
</ol>

⚙️ How it works
- ul = unordered list (bullets).
- ol = ordered list (numbers).
- li = list item inside either.

✅ When to use
- Navigation menus, steps, bullet points.

💡 Example
<ul>
    <li>Apple</li>
    <li>Banana</li>
    <li>Cherry</li>
</ul>""",

"tables": """📌 Definition
HTML tables display data in rows and columns.

📝 Syntax
<table>
    <thead>
        <tr><th>Header</th></tr>
    </thead>
    <tbody>
        <tr><td>Data</td></tr>
    </tbody>
</table>

⚙️ How it works
- table wraps everything.
- tr = table row.
- th = header cell (bold, centered).
- td = data cell.

✅ When to use
- Schedules, results, comparisons, data grids.

💡 Example
<table border="1">
    <tr><th>Name</th><th>Age</th></tr>
    <tr><td>Alice</td><td>25</td></tr>
    <tr><td>Bob</td><td>30</td></tr>
</table>""",

"forms": """📌 Definition
HTML forms collect user input and send it to a server.

📝 Syntax
<form action="url" method="post">
    <input type="text" name="field" placeholder="Enter text">
    <input type="email" name="email">
    <input type="password" name="pass">
    <input type="checkbox" name="agree">
    <input type="radio" name="gender" value="male">
    <select name="city"><option>London</option></select>
    <textarea name="msg"></textarea>
    <button type="submit">Submit</button>
</form>

⚙️ How it works
- action = where to send data.
- method = get (URL) or post (hidden).

✅ When to use
- Login, registration, search, contact pages.

💡 Example
<form>
    <label>Name: <input type="text" name="name" required></label><br>
    <button type="submit">Submit</button>
</form>""",

"semantic elements": """📌 Definition
Semantic elements clearly describe their meaning to browsers and developers.

📝 Syntax
<header>   - top of page/section
<nav>      - navigation links
<main>     - main content
<section>  - thematic section
<article>  - independent content
<aside>    - sidebar content
<footer>   - bottom of page/section

⚙️ How it works
- Replace generic <div> with meaningful tags.
- Helps search engines and screen readers.

✅ When to use
- Always — for better accessibility and SEO.

💡 Example
<header><h1>My Website</h1></header>
<nav><a href="#">Home</a> | <a href="#">About</a></nav>
<main><p>Main content here.</p></main>
<footer><p>© 2024</p></footer>""",

"div and span": """📌 Definition
div and span are generic containers for grouping elements.

📝 Syntax
<div>block-level container</div>
<span>inline container</span>

⚙️ How it works
- div: block element, takes full width, used for sections.
- span: inline element, only as wide as content, used inside text.

✅ When to use
- Grouping elements for styling with CSS.

💡 Example
<div class="card">
    <h2>Title</h2>
    <p>This is <span style="color:red">important</span> text.</p>
</div>""",

"attributes": """📌 Definition
Attributes provide extra information about HTML elements.

📝 Syntax
<tag attribute="value">

Common attributes:
id="unique-name"     - unique identifier
class="name"         - CSS class
href="url"           - link destination
src="path"           - image/script source
alt="text"           - alternative text
type="text"          - input type
name="field"         - form field name
placeholder="hint"   - input hint text
required             - field is required
disabled             - element is disabled

⚙️ How it works
- Written inside the opening tag.
- Most have name="value" format.

✅ When to use
- Every HTML element can have attributes.

💡 Example
<input type="email" id="email" name="email" placeholder="Enter email" required>""",

"meta tags": """📌 Definition
Meta tags provide metadata about the HTML page (not visible to users).

📝 Syntax
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="description" content="Page description">
<meta name="keywords" content="html, css, web">
<meta name="author" content="Name">

⚙️ How it works
- Placed inside <head>.
- charset sets character encoding.
- viewport makes page responsive on mobile.

✅ When to use
- Every HTML page should have charset and viewport meta tags.

💡 Example
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>My Page</title>
</head>""",

"comments": """📌 Definition
HTML comments are notes in the code that are not displayed in the browser.

📝 Syntax
<!-- This is a comment -->

⚙️ How it works
- Everything between <!-- and --> is ignored by the browser.
- Visible in page source code.

✅ When to use
- Explaining code, temporarily disabling elements.

💡 Example
<!-- Navigation section -->
<nav>
    <a href="#">Home</a>
</nav>
<!-- End navigation -->""",

"iframe": """📌 Definition
An iframe embeds another webpage inside the current page.

📝 Syntax
<iframe src="url" width="600" height="400" title="Description"></iframe>

⚙️ How it works
- Loads another page inside a frame.
- Can embed maps, videos, other websites.

✅ When to use
- Embedding Google Maps, YouTube videos, external content.

💡 Example
<iframe
    src="https://www.google.com/maps/embed?..."
    width="600"
    height="450"
    title="Map">
</iframe>""",

},  # end html

# ════════════════════════════════════════════════════════════════════════════
# CSS
# ════════════════════════════════════════════════════════════════════════════
"css": {

"selectors": """📌 Definition
CSS selectors target HTML elements to apply styles.

📝 Syntax
p { }              /* element selector */
.classname { }     /* class selector */
#idname { }        /* id selector */
* { }              /* universal selector */
p.class { }        /* element + class */
p, h1 { }          /* multiple selectors */
div > p { }        /* direct child */
div p { }          /* descendant */

⚙️ How it works
- Browser matches selector to HTML elements.
- Applies styles inside { }.

✅ When to use
- Every time you write CSS.

💡 Example
p { color: blue; }
.title { font-size: 24px; font-weight: bold; }
#header { background-color: #333; color: white; }""",

"box model": """📌 Definition
The CSS box model describes the space around every HTML element.

📝 Syntax
element {
    width: 200px;
    height: 100px;
    padding: 10px;       /* inside border */
    border: 2px solid black;
    margin: 20px;        /* outside border */
    box-sizing: border-box;
}

⚙️ How it works
- Content → Padding → Border → Margin (inside out).
- box-sizing: border-box includes padding and border in width.

✅ When to use
- Controlling spacing and size of elements.

💡 Example
div {
    width: 200px;
    padding: 20px;
    border: 2px solid black;
    margin: 10px;
}""",

"display": """📌 Definition
The display property controls how an element is rendered on the page.

📝 Syntax
display: block;        /* full width, new line */
display: inline;       /* only as wide as content */
display: inline-block; /* inline but can set width/height */
display: none;         /* hidden, takes no space */
display: flex;         /* flexbox container */
display: grid;         /* grid container */

⚙️ How it works
- block: div, p, h1 — takes full width.
- inline: span, a — sits in line with text.
- none: hides element completely.

✅ When to use
- Controlling layout and visibility.

💡 Example
.hidden { display: none; }
.inline-btn { display: inline-block; padding: 10px 20px; }""",

"position": """📌 Definition
The position property controls how an element is placed on the page.

📝 Syntax
position: static;    /* default, normal flow */
position: relative;  /* offset from normal position */
position: absolute;  /* relative to nearest positioned parent */
position: fixed;     /* fixed to viewport (stays on scroll) */
position: sticky;    /* sticks when scrolling past it */

top: 10px; right: 10px; bottom: 10px; left: 10px;

⚙️ How it works
- Use top/right/bottom/left to offset positioned elements.

✅ When to use
- Sticky headers, floating buttons, overlays, tooltips.

💡 Example
.navbar {
    position: fixed;
    top: 0;
    width: 100%;
    background: #333;
}""",

"flexbox": """📌 Definition
Flexbox is a CSS layout system for arranging items in a row or column.

📝 Syntax
.container {
    display: flex;
    flex-direction: row;      /* row | column */
    justify-content: center;  /* horizontal alignment */
    align-items: center;      /* vertical alignment */
    flex-wrap: wrap;          /* wrap to next line */
    gap: 10px;                /* space between items */
}

justify-content values: flex-start, flex-end, center, space-between, space-around
align-items values: flex-start, flex-end, center, stretch

⚙️ How it works
- Parent becomes flex container.
- Children become flex items.

✅ When to use
- Centering elements, navigation bars, card layouts.

💡 Example
.container {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 20px;
}""",

"grid": """📌 Definition
CSS Grid is a 2D layout system for rows and columns.

📝 Syntax
.container {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    grid-template-rows: auto;
    gap: 20px;
}

⚙️ How it works
- Divides container into rows and columns.
- 1fr = one fraction of available space.
- Items placed automatically or manually.

✅ When to use
- Page layouts, image galleries, dashboards.

💡 Example
.container {
    display: grid;
    grid-template-columns: 1fr 2fr 1fr;
    gap: 15px;
}""",

"colors": """📌 Definition
CSS supports multiple ways to specify colors.

📝 Syntax
color: red;                    /* named color */
color: #ff0000;                /* hex */
color: rgb(255, 0, 0);         /* rgb */
color: rgba(255, 0, 0, 0.5);   /* rgb + opacity */
color: hsl(0, 100%, 50%);      /* hue, saturation, lightness */

⚙️ How it works
- All formats represent the same colors differently.
- rgba and hsla include alpha (transparency) channel.

✅ When to use
- Styling text, backgrounds, borders.

💡 Example
body { background-color: #f0f0f0; }
h1 { color: #333333; }
.highlight { background: rgba(255, 255, 0, 0.3); }""",

"typography": """📌 Definition
Typography CSS properties control how text looks.

📝 Syntax
font-family: "Arial", sans-serif;
font-size: 16px;
font-weight: bold;       /* normal | bold | 100-900 */
font-style: italic;
line-height: 1.5;
text-align: center;      /* left | right | center | justify */
text-decoration: underline;
text-transform: uppercase;
letter-spacing: 2px;
color: #333;

⚙️ How it works
- Applied to text-containing elements.
- font-family lists fallback fonts.

✅ When to use
- Styling all text on the page.

💡 Example
body {
    font-family: "Segoe UI", Arial, sans-serif;
    font-size: 16px;
    line-height: 1.6;
    color: #333;
}""",

"background": """📌 Definition
Background properties set the background of an element.

📝 Syntax
background-color: #fff;
background-image: url("image.jpg");
background-repeat: no-repeat;
background-position: center;
background-size: cover;
background: linear-gradient(135deg, #4f8ef7, #9b59b6);

⚙️ How it works
- background is shorthand for all background properties.
- cover scales image to cover entire element.

✅ When to use
- Page backgrounds, hero sections, card backgrounds.

💡 Example
body {
    background: linear-gradient(135deg, #667eea, #764ba2);
    min-height: 100vh;
}""",

"border": """📌 Definition
Border properties add a line around an element.

📝 Syntax
border: width style color;
border: 2px solid black;
border-radius: 10px;     /* rounded corners */
border-top: 3px solid red;
border-bottom: 1px dashed gray;
outline: 2px solid blue; /* outside border, no space */

⚙️ How it works
- border is shorthand for border-width, border-style, border-color.
- border-radius rounds corners.

✅ When to use
- Cards, buttons, input fields, dividers.

💡 Example
.card {
    border: 1px solid #ddd;
    border-radius: 12px;
    padding: 20px;
}""",

"transitions": """📌 Definition
CSS transitions animate property changes smoothly over time.

📝 Syntax
transition: property duration timing-function delay;
transition: all 0.3s ease;
transition: background-color 0.5s ease-in-out;

⚙️ How it works
- When a property changes (e.g. on hover), it animates smoothly.
- duration: how long the animation takes.
- timing-function: ease, linear, ease-in, ease-out.

✅ When to use
- Hover effects, button states, menu animations.

💡 Example
button {
    background: blue;
    transition: background 0.3s ease;
}
button:hover {
    background: darkblue;
}""",

"animations": """📌 Definition
CSS animations create complex, multi-step animations using keyframes.

📝 Syntax
@keyframes name {
    0%   { property: value; }
    100% { property: value; }
}
element {
    animation: name duration timing iteration;
}

⚙️ How it works
- @keyframes defines the animation steps.
- animation property applies it to an element.

✅ When to use
- Loading spinners, bouncing elements, fade effects.

💡 Example
@keyframes spin {
    from { transform: rotate(0deg); }
    to   { transform: rotate(360deg); }
}
.spinner {
    animation: spin 1s linear infinite;
}""",

"media queries": """📌 Definition
Media queries apply different CSS styles based on screen size (responsive design).

📝 Syntax
@media (max-width: 768px) {
    /* styles for screens 768px and smaller */
}
@media (min-width: 1200px) {
    /* styles for large screens */
}

⚙️ How it works
- Browser checks screen width.
- If condition matches, applies those styles.

✅ When to use
- Making websites work on mobile, tablet, and desktop.

💡 Example
.container { width: 1200px; }

@media (max-width: 768px) {
    .container { width: 100%; padding: 0 15px; }
}""",

"pseudo classes": """📌 Definition
Pseudo-classes style elements based on their state or position.

📝 Syntax
a:hover      { }  /* mouse over */
a:focus      { }  /* keyboard focus */
input:focus  { }
li:first-child { }
li:last-child  { }
li:nth-child(2) { }
button:disabled { }
input:checked   { }

⚙️ How it works
- Added after selector with colon.
- Applied when element is in that state.

✅ When to use
- Hover effects, form styling, list styling.

💡 Example
a { color: blue; }
a:hover { color: red; text-decoration: underline; }
li:nth-child(odd) { background: #f0f0f0; }""",

"pseudo elements": """📌 Definition
Pseudo-elements style specific parts of an element.

📝 Syntax
::before  /* insert content before element */
::after   /* insert content after element */
::first-line  /* first line of text */
::first-letter /* first letter */
::placeholder  /* input placeholder text */

⚙️ How it works
- Added after selector with double colon.
- ::before and ::after require content property.

✅ When to use
- Decorative elements, icons, clearing floats.

💡 Example
.btn::before {
    content: "→ ";
}
input::placeholder {
    color: #999;
    font-style: italic;
}""",

"css variables": """📌 Definition
CSS variables (custom properties) store reusable values.

📝 Syntax
:root {
    --primary-color: #4f8ef7;
    --font-size: 16px;
}
element {
    color: var(--primary-color);
    font-size: var(--font-size);
}

⚙️ How it works
- Defined with -- prefix, usually in :root.
- Used with var() function.
- Change once, updates everywhere.

✅ When to use
- Theme colors, spacing, font sizes — any repeated value.

💡 Example
:root {
    --bg: #ffffff;
    --text: #333333;
}
body { background: var(--bg); color: var(--text); }""",

"units": """📌 Definition
CSS units define the size of elements and spacing.

📝 Syntax
px   - pixels (fixed)
em   - relative to parent font-size
rem  - relative to root font-size
%    - percentage of parent
vw   - viewport width (1vw = 1% of screen width)
vh   - viewport height (1vh = 1% of screen height)
fr   - fraction (used in grid)

⚙️ How it works
- px: absolute, predictable.
- em/rem: scales with font size.
- vw/vh: scales with screen size.

✅ When to use
- px for borders/shadows, rem for fonts, % for widths, vw/vh for full-screen layouts.

💡 Example
body { font-size: 16px; }
h1 { font-size: 2rem; }    /* 32px */
.container { width: 80%; }
.hero { height: 100vh; }""",

"z-index": """📌 Definition
z-index controls the stacking order of overlapping elements.

📝 Syntax
element {
    position: relative; /* or absolute/fixed */
    z-index: 10;
}

⚙️ How it works
- Higher z-index = appears on top.
- Only works on positioned elements (not static).

✅ When to use
- Modals, dropdowns, tooltips, overlays.

💡 Example
.modal {
    position: fixed;
    z-index: 1000;
}
.overlay {
    position: fixed;
    z-index: 999;
    background: rgba(0,0,0,0.5);
}""",

"specificity": """📌 Definition
Specificity determines which CSS rule wins when multiple rules target the same element.

📝 Syntax
Specificity order (highest to lowest):
1. Inline styles: style="..."
2. ID selectors: #id
3. Class selectors: .class, :hover
4. Element selectors: p, div

⚙️ How it works
- More specific selector wins.
- Same specificity → last rule wins.
- !important overrides everything (use sparingly).

✅ When to use
- Understanding why your styles aren't applying.

💡 Example
p { color: blue; }           /* specificity: 0,0,1 */
.text { color: green; }      /* specificity: 0,1,0 */
#main { color: red; }        /* specificity: 1,0,0 */
/* #main wins → text is red */""",

},  # end css

# ════════════════════════════════════════════════════════════════════════════
# SQL
# ════════════════════════════════════════════════════════════════════════════
"sql": {

"select": """📌 Definition
SELECT retrieves data from a database table.

📝 Syntax
SELECT * FROM table_name;
SELECT col1, col2 FROM table_name;
SELECT col AS alias FROM table_name;

⚙️ How it works
- * means all columns.
- Specify column names to get only those.
- AS creates an alias (rename in output).

✅ When to use
- Whenever you need to read/fetch data.

💡 Example
SELECT name, age FROM students;

Output:
name  | age
------|----
Alice | 20
Bob   | 22""",

"where": """📌 Definition
WHERE filters rows based on a condition.

📝 Syntax
SELECT * FROM table WHERE condition;

Operators: = != > < >= <=
           AND OR NOT
           BETWEEN x AND y
           IN (val1, val2)
           LIKE 'pattern%'

⚙️ How it works
- Only rows matching the condition are returned.
- % in LIKE = any characters. _ = one character.

✅ When to use
- When you need specific rows, not all data.

💡 Example
SELECT * FROM students WHERE age > 20;
SELECT * FROM students WHERE name LIKE 'A%';
SELECT * FROM students WHERE age BETWEEN 18 AND 25;""",

"order by": """📌 Definition
ORDER BY sorts the result set by one or more columns.

📝 Syntax
SELECT * FROM table ORDER BY column ASC;
SELECT * FROM table ORDER BY column DESC;
SELECT * FROM table ORDER BY col1 ASC, col2 DESC;

⚙️ How it works
- ASC = ascending (A-Z, 0-9) — default.
- DESC = descending (Z-A, 9-0).

✅ When to use
- Displaying sorted results (alphabetical, by date, by score).

💡 Example
SELECT name, age FROM students ORDER BY age DESC;

Output: Students sorted from oldest to youngest.""",

"limit": """📌 Definition
LIMIT restricts the number of rows returned.

📝 Syntax
SELECT * FROM table LIMIT n;
SELECT * FROM table LIMIT n OFFSET m;

⚙️ How it works
- LIMIT n: returns first n rows.
- OFFSET m: skips first m rows (for pagination).

✅ When to use
- Pagination, getting top N results.

💡 Example
SELECT * FROM students ORDER BY score DESC LIMIT 3;
-- Returns top 3 students by score

SELECT * FROM students LIMIT 10 OFFSET 20;
-- Returns rows 21-30 (page 3 of 10 per page)""",

"insert": """📌 Definition
INSERT adds new rows to a table.

📝 Syntax
INSERT INTO table (col1, col2) VALUES (val1, val2);
INSERT INTO table VALUES (val1, val2, val3);

⚙️ How it works
- Column names and values must match in order.
- Can insert multiple rows at once.

✅ When to use
- Adding new records to a table.

💡 Example
INSERT INTO students (name, age, grade)
VALUES ('Alice', 20, 'A');

INSERT INTO students (name, age, grade) VALUES
('Bob', 22, 'B'),
('Carol', 21, 'A');""",

"update": """📌 Definition
UPDATE modifies existing rows in a table.

📝 Syntax
UPDATE table SET column = value WHERE condition;
UPDATE table SET col1 = val1, col2 = val2 WHERE condition;

⚙️ How it works
- SET changes the column value.
- WHERE limits which rows are updated.
- ⚠️ Without WHERE, ALL rows are updated!

✅ When to use
- Changing existing data.

💡 Example
UPDATE students SET grade = 'A' WHERE name = 'Bob';
UPDATE students SET age = age + 1 WHERE id = 5;""",

"delete": """📌 Definition
DELETE removes rows from a table.

📝 Syntax
DELETE FROM table WHERE condition;
DELETE FROM table;  -- deletes ALL rows!

⚙️ How it works
- Removes rows matching the condition.
- ⚠️ Without WHERE, ALL rows are deleted!

✅ When to use
- Removing specific records.

💡 Example
DELETE FROM students WHERE id = 3;
DELETE FROM students WHERE grade = 'F';""",

"create table": """📌 Definition
CREATE TABLE creates a new table in the database.

📝 Syntax
CREATE TABLE table_name (
    column1 datatype constraints,
    column2 datatype constraints
);

Data types: INT, VARCHAR(n), TEXT, DATE, BOOLEAN, DECIMAL(p,s), FLOAT
Constraints: PRIMARY KEY, NOT NULL, UNIQUE, DEFAULT value, AUTO_INCREMENT

⚙️ How it works
- Defines the structure (schema) of the table.
- Each column has a name, type, and optional constraints.

✅ When to use
- Setting up a new database table.

💡 Example
CREATE TABLE students (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    age INT,
    email VARCHAR(100) UNIQUE,
    grade CHAR(1) DEFAULT 'C',
    enrolled_at DATE
);""",

"alter table": """📌 Definition
ALTER TABLE modifies an existing table structure.

📝 Syntax
ALTER TABLE table ADD column datatype;
ALTER TABLE table DROP COLUMN column;
ALTER TABLE table MODIFY COLUMN column new_datatype;
ALTER TABLE table RENAME TO new_name;

⚙️ How it works
- Changes the table structure without losing data.

✅ When to use
- Adding new columns, changing data types, renaming.

💡 Example
ALTER TABLE students ADD phone VARCHAR(15);
ALTER TABLE students DROP COLUMN phone;
ALTER TABLE students MODIFY COLUMN age SMALLINT;""",

"drop table": """📌 Definition
DROP TABLE permanently deletes a table and all its data.

📝 Syntax
DROP TABLE table_name;
DROP TABLE IF EXISTS table_name;

⚙️ How it works
- Removes the table completely.
- ⚠️ Cannot be undone! All data is lost.

✅ When to use
- Removing tables you no longer need.

💡 Example
DROP TABLE IF EXISTS temp_data;""",

"primary key": """📌 Definition
A PRIMARY KEY uniquely identifies each row in a table.

📝 Syntax
id INT PRIMARY KEY AUTO_INCREMENT
-- or
PRIMARY KEY (col1, col2)  -- composite key

⚙️ How it works
- Must be unique for every row.
- Cannot be NULL.
- AUTO_INCREMENT generates it automatically.

✅ When to use
- Every table should have a primary key.

💡 Example
CREATE TABLE users (
    id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(50) NOT NULL
);""",

"foreign key": """📌 Definition
A FOREIGN KEY links a column in one table to the PRIMARY KEY of another table.

📝 Syntax
FOREIGN KEY (column) REFERENCES other_table(column)

⚙️ How it works
- Enforces referential integrity.
- Cannot insert a value that doesn't exist in the referenced table.

✅ When to use
- Linking related tables (orders → customers, posts → users).

💡 Example
CREATE TABLE orders (
    id INT PRIMARY KEY AUTO_INCREMENT,
    customer_id INT,
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);""",

"inner join": """📌 Definition
INNER JOIN returns rows that have matching values in both tables.

📝 Syntax
SELECT a.col, b.col
FROM table1 a
INNER JOIN table2 b ON a.id = b.id;

⚙️ How it works
- Only rows with a match in BOTH tables are returned.
- Non-matching rows are excluded.

✅ When to use
- Getting related data from two tables.

💡 Example
SELECT students.name, courses.course_name
FROM students
INNER JOIN enrollments ON students.id = enrollments.student_id
INNER JOIN courses ON enrollments.course_id = courses.id;""",

"left join": """📌 Definition
LEFT JOIN returns all rows from the left table and matching rows from the right.

📝 Syntax
SELECT a.col, b.col
FROM table1 a
LEFT JOIN table2 b ON a.id = b.id;

⚙️ How it works
- All rows from left table included.
- Right table columns are NULL if no match.

✅ When to use
- When you want all records from one table, even without a match.

💡 Example
SELECT students.name, grades.score
FROM students
LEFT JOIN grades ON students.id = grades.student_id;
-- Shows all students, NULL score if no grade recorded""",

"group by": """📌 Definition
GROUP BY groups rows with the same value and applies aggregate functions.

📝 Syntax
SELECT column, FUNCTION(col)
FROM table
GROUP BY column;

Aggregate functions:
COUNT(*) - count rows
SUM(col) - total
AVG(col) - average
MAX(col) - maximum
MIN(col) - minimum

⚙️ How it works
- Rows with same value are grouped.
- Aggregate function applies per group.

✅ When to use
- Counting, summing, averaging by category.

💡 Example
SELECT department, COUNT(*) as total, AVG(salary) as avg_salary
FROM employees
GROUP BY department;""",

"having": """📌 Definition
HAVING filters groups after GROUP BY (like WHERE but for groups).

📝 Syntax
SELECT column, COUNT(*)
FROM table
GROUP BY column
HAVING COUNT(*) > 5;

⚙️ How it works
- WHERE filters rows before grouping.
- HAVING filters groups after grouping.

✅ When to use
- Filtering aggregated results.

💡 Example
SELECT department, COUNT(*) as total
FROM employees
GROUP BY department
HAVING COUNT(*) > 10;
-- Only departments with more than 10 employees""",

"subquery": """📌 Definition
A subquery is a query nested inside another query.

📝 Syntax
SELECT * FROM table
WHERE column = (SELECT column FROM table WHERE condition);

⚙️ How it works
- Inner query runs first.
- Result used by outer query.

✅ When to use
- When you need the result of one query to filter another.

💡 Example
SELECT name FROM students
WHERE age = (SELECT MAX(age) FROM students);
-- Returns the oldest student""",

"distinct": """📌 Definition
DISTINCT removes duplicate values from the result.

📝 Syntax
SELECT DISTINCT column FROM table;

⚙️ How it works
- Returns only unique values.

✅ When to use
- Finding unique values in a column.

💡 Example
SELECT DISTINCT city FROM customers;
-- Returns each city only once""",

"null handling": """📌 Definition
NULL represents a missing or unknown value. Special operators handle NULL.

📝 Syntax
WHERE column IS NULL
WHERE column IS NOT NULL
COALESCE(column, default_value)
IFNULL(column, default_value)

⚙️ How it works
- NULL ≠ 0 or empty string.
- Cannot use = NULL, must use IS NULL.
- COALESCE returns first non-NULL value.

✅ When to use
- Checking for missing data, providing defaults.

💡 Example
SELECT name, COALESCE(phone, 'No phone') as phone
FROM students
WHERE email IS NOT NULL;""",

"indexes": """📌 Definition
An index speeds up data retrieval by creating a lookup structure on a column.

📝 Syntax
CREATE INDEX index_name ON table(column);
CREATE UNIQUE INDEX index_name ON table(column);
DROP INDEX index_name ON table;

⚙️ How it works
- Like a book index — faster to find data.
- Slows down INSERT/UPDATE/DELETE slightly.

✅ When to use
- Columns used frequently in WHERE, JOIN, ORDER BY.

💡 Example
CREATE INDEX idx_name ON students(name);
-- Now searching by name is much faster""",

"views": """📌 Definition
A view is a saved SQL query that acts like a virtual table.

📝 Syntax
CREATE VIEW view_name AS
SELECT columns FROM table WHERE condition;

SELECT * FROM view_name;
DROP VIEW view_name;

⚙️ How it works
- View stores the query, not the data.
- Querying the view runs the stored query.

✅ When to use
- Simplifying complex queries, security (hide sensitive columns).

💡 Example
CREATE VIEW active_students AS
SELECT name, email FROM students WHERE status = 'active';

SELECT * FROM active_students;""",

"transactions": """📌 Definition
A transaction groups multiple SQL operations into one atomic unit.

📝 Syntax
BEGIN;
    SQL statement 1;
    SQL statement 2;
COMMIT;   -- save all changes

-- or if something goes wrong:
ROLLBACK; -- undo all changes

⚙️ How it works
- All operations succeed together or all fail together.
- COMMIT saves changes permanently.
- ROLLBACK undoes all changes since BEGIN.

✅ When to use
- Bank transfers, order processing — any multi-step operation.

💡 Example
BEGIN;
    UPDATE accounts SET balance = balance - 500 WHERE id = 1;
    UPDATE accounts SET balance = balance + 500 WHERE id = 2;
COMMIT;
-- Both updates happen together or neither does""",

},  # end sql

}  # end CONCEPTS
