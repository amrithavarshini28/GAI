"""
ai_engine.py
Primary: OpenRouter API
Fallback: Rule-based engine for common beginner prompts
"""
import re
import os
import requests
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).with_name(".env"))

OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"
DEFAULT_MODEL = os.environ.get("OPENROUTER_MODEL", "qwen/qwen3.6-plus")
OPENROUTER_API_KEY = os.environ.get("OPENROUTER_API_KEY", "")
OPENROUTER_SITE_URL = os.environ.get("OPENROUTER_SITE_URL", "http://127.0.0.1:5000")
OPENROUTER_APP_NAME = os.environ.get("OPENROUTER_APP_NAME", "Ruby")
OPENROUTER_TIMEOUT_SECONDS = int(os.environ.get("OPENROUTER_TIMEOUT_SECONDS", "45"))
OPENROUTER_GENERATE_MAX_TOKENS = int(os.environ.get("OPENROUTER_GENERATE_MAX_TOKENS", "1800"))
OPENROUTER_EXPLAIN_MAX_TOKENS = int(os.environ.get("OPENROUTER_EXPLAIN_MAX_TOKENS", "1800"))
OPENROUTER_CONCEPT_MAX_TOKENS = int(os.environ.get("OPENROUTER_CONCEPT_MAX_TOKENS", "1400"))
SUPPORTED_LANGUAGES = {"html", "css", "java", "python", "javascript", "sql"}

LANGUAGE_HINTS = {
    "html": "Return semantic HTML only, with accessible structure.",
    "css": "Return CSS only, using readable selectors and responsive rules.",
    "javascript": "Return modern JavaScript only, with clear variable names.",
    "python": "Return Python 3 code only, with beginner-friendly comments.",
    "java": "Return Java code only, including a complete class when needed.",
    "sql": "Return SQL only, with clear table and column names.",
}

LANG_SIGNATURES = {
    "python":     ["def ", "import ", "print(", "elif ", "self."],
    "javascript": ["function ", "const ", "let ", "var ", "console.log", "=>"],
    "java":       ["public class", "system.out", "void ", "import java"],
    "html":       ["<!doctype", "<html", "<div", "<body", "<head"],
    "css":        ["margin:", "padding:", "color:", "font-size:", "display:"],
    "sql":        ["select ", "from ", "where ", "insert ", "update ", "create table"],
}

def detect_language(code):
    lower = code.lower()
    scores = {lang: sum(1 for s in sigs if s in lower) for lang, sigs in LANG_SIGNATURES.items()}
    best = max(scores, key=lambda k: scores[k])
    return best if scores[best] > 0 else "unknown"

def is_code_incomplete(code):
    opens  = code.count("{") + code.count("(") + code.count("[")
    closes = code.count("}") + code.count(")") + code.count("]")
    return abs(opens - closes) > 2

# ---------------------------------------------------------------------------
# PYTHON TEMPLATES
# ---------------------------------------------------------------------------
def _python(p):
    # Print 1 to N
    m = re.search(r"print\s+(?:numbers?\s+)?(?:from\s+)?1\s+to\s+(\d+)", p)
    if m:
        n = int(m.group(1))
        return f"for i in range(1, {n+1}):\n    print(i)"

    # Print N to 1
    m = re.search(r"print\s+(?:numbers?\s+)?(?:from\s+)?(\d+)\s+to\s+1", p)
    if m:
        n = m.group(1)
        return f"for i in range({n}, 0, -1):\n    print(i)"

    # Arithmetic with switch/match
    if (
        "calculator" in p
        or ("arithmetic" in p or "operation" in p)
        and ("switch" in p or "match" in p)
    ):
        return (
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "op = input('Enter operator (+, -, *, /): ')\n\n"
            "match op:\n"
            "    case '+': print('Result:', a + b)\n"
            "    case '-': print('Result:', a - b)\n"
            "    case '*': print('Result:', a * b)\n"
            "    case '/': print('Result:', a / b if b != 0 else 'Cannot divide by zero')\n"
            "    case _: print('Invalid operator')"
        )

    # Add two numbers
    if re.search(r"\badd\b|\bsum\b|\baddition\b", p) and re.search(r"\btwo\b|\b2\b", p):
        return (
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "print('Sum:', a + b)"
        )

    # Subtract
    if re.search(r"\bsubtract\b|\bdifference\b|\bsubtraction\b", p) and re.search(r"\btwo\b|\b2\b", p):
        return (
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "print('Difference:', a - b)"
        )

    # Multiply
    if re.search(r"\bmultiply\b|\bproduct\b|\bmultiplication\b", p) and re.search(r"\btwo\b|\b2\b", p):
        return (
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "print('Product:', a * b)"
        )

    # Divide
    if re.search(r"\bdivide\b|\bdivision\b|\bquotient\b", p) and re.search(r"\btwo\b|\b2\b", p):
        return (
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "if b != 0:\n"
            "    print('Quotient:', a / b)\n"
            "else:\n"
            "    print('Cannot divide by zero')"
        )

    # Factorial
    if "factorial" in p:
        return (
            "n = int(input('Enter a number: '))\n"
            "result = 1\n"
            "for i in range(1, n + 1):\n"
            "    result *= i\n"
            "print('Factorial:', result)"
        )

    # Fibonacci
    if "fibonacci" in p or "fib" in p:
        m = re.search(r"(\d+)\s+terms?", p)
        if m:
            n = m.group(1)
            return (
                f"n = {n}\n"
                "a, b = 0, 1\n"
                "for _ in range(n):\n"
                "    print(a, end=' ')\n"
                "    a, b = b, a + b"
            )
        return (
            "n = int(input('Enter number of terms: '))\n"
            "a, b = 0, 1\n"
            "for _ in range(n):\n"
            "    print(a, end=' ')\n"
            "    a, b = b, a + b"
        )

    # Prime check
    if "prime" in p:
        return (
            "n = int(input('Enter a number: '))\n"
            "if n < 2:\n"
            "    print('Not prime')\n"
            "else:\n"
            "    for i in range(2, int(n**0.5) + 1):\n"
            "        if n % i == 0:\n"
            "            print('Not prime')\n"
            "            break\n"
            "    else:\n"
            "        print('Prime')"
        )

    # Palindrome
    if "palindrome" in p:
        return (
            "s = input('Enter a string: ')\n"
            "if s == s[::-1]:\n"
            "    print('Palindrome')\n"
            "else:\n"
            "    print('Not a palindrome')"
        )

    # Reverse string
    if "reverse" in p and "string" in p:
        return (
            "s = input('Enter a string: ')\n"
            "print(s[::-1])"
        )

    # Even or odd
    if re.search(r"\beven\b|\bodd\b", p):
        return (
            "n = int(input('Enter a number: '))\n"
            "if n % 2 == 0:\n"
            "    print('Even')\n"
            "else:\n"
            "    print('Odd')"
        )

    # Largest of two
    if re.search(r"largest|greatest|maximum|bigger", p) and re.search(r"\btwo\b|\b2\b", p):
        return (
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "print('Largest:', a if a > b else b)"
        )

    # Largest of three
    if re.search(r"largest|greatest|maximum", p) and re.search(r"\bthree\b|\b3\b", p):
        return (
            "a = float(input('Enter first number: '))\n"
            "b = float(input('Enter second number: '))\n"
            "c = float(input('Enter third number: '))\n"
            "print('Largest:', max(a, b, c))"
        )

    # Multiplication table
    if re.search(r"multiplication\s*table|times\s*table", p):
        m = re.search(r"of\s+(\d+)", p)
        if m:
            n = m.group(1)
            return "\n".join([f"print('{n} x {i} =', {n} * {i})" for i in range(1, 11)])
        return (
            "n = int(input('Enter a number: '))\n"
            "for i in range(1, 11):\n"
            "    print(n, 'x', i, '=', n * i)"
        )

    # Swap two numbers
    if "swap" in p and re.search(r"\btwo\b|\b2\b", p):
        return (
            "a = input('Enter first value: ')\n"
            "b = input('Enter second value: ')\n"
            "a, b = b, a\n"
            "print('After swap: a =', a, ', b =', b)"
        )

    # Armstrong number
    if "armstrong" in p:
        return (
            "n = int(input('Enter a number: '))\n"
            "digits = str(n)\n"
            "power = len(digits)\n"
            "total = sum(int(d) ** power for d in digits)\n"
            "if total == n:\n"
            "    print('Armstrong number')\n"
            "else:\n"
            "    print('Not an Armstrong number')"
        )

    # GCD / HCF
    if re.search(r"\bgcd\b|\bhcf\b|greatest common", p):
        return (
            "import math\n"
            "a = int(input('Enter first number: '))\n"
            "b = int(input('Enter second number: '))\n"
            "print('GCD:', math.gcd(a, b))"
        )

    # LCM
    if re.search(r"\blcm\b|least common", p):
        return (
            "import math\n"
            "a = int(input('Enter first number: '))\n"
            "b = int(input('Enter second number: '))\n"
            "print('LCM:', abs(a * b) // math.gcd(a, b))"
        )

    # Square root
    if re.search(r"square\s*root|sqrt", p):
        return (
            "import math\n"
            "n = float(input('Enter a number: '))\n"
            "print('Square root:', math.sqrt(n))"
        )

    # Power / exponent
    if re.search(r"\bpower\b|\bexponent\b|\b\*\*\b", p):
        return (
            "base = float(input('Enter base: '))\n"
            "exp = float(input('Enter exponent: '))\n"
            "print('Result:', base ** exp)"
        )

    # Sort list
    if re.search(r"sort\b", p) and re.search(r"list|array|numbers", p):
        return (
            "n = int(input('How many numbers? '))\n"
            "nums = [float(input(f'Enter number {i+1}: ')) for i in range(n)]\n"
            "nums.sort()\n"
            "print('Sorted:', nums)"
        )

    # Count vowels
    if "vowel" in p and re.search(r"count|find", p):
        return (
            "s = input('Enter a string: ')\n"
            "count = sum(1 for c in s.lower() if c in 'aeiou')\n"
            "print('Vowels:', count)"
        )

    # String length
    if re.search(r"length|len\b", p) and "string" in p:
        return (
            "s = input('Enter a string: ')\n"
            "print('Length:', len(s))"
        )

    # Uppercase / lowercase
    if re.search(r"upper\s*case|uppercase|to upper", p):
        return (
            "s = input('Enter a string: ')\n"
            "print(s.upper())"
        )
    if re.search(r"lower\s*case|lowercase|to lower", p):
        return (
            "s = input('Enter a string: ')\n"
            "print(s.lower())"
        )

    # Hello world
    if "hello world" in p or "hello, world" in p:
        return "print('Hello, World!')"

    # Simple print
    m = re.search(r"print\s+['\"]?(.+?)['\"]?\s*$", p)
    if m and len(p) < 50:
        return f"print('{m.group(1).strip()}')"

    return None

# ---------------------------------------------------------------------------
# JAVA TEMPLATES
# ---------------------------------------------------------------------------
def _java(p):
    wrap = lambda body: (
        "import java.util.Scanner;\n\npublic class Main {\n"
        "    public static void main(String[] args) {\n"
        "        Scanner sc = new Scanner(System.in);\n"
        f"{body}\n"
        "    }\n}"
    )

    if (
        "calculator" in p
        or ("arithmetic" in p or "operation" in p)
        and "switch" in p
    ):
        return (
            "import java.util.Scanner;\n\npublic class Main {\n"
            "    public static void main(String[] args) {\n"
            "        Scanner sc = new Scanner(System.in);\n"
            "        System.out.print(\"Enter first number: \");\n"
            "        double a = sc.nextDouble();\n"
            "        System.out.print(\"Enter operator (+,-,*,/): \");\n"
            "        char op = sc.next().charAt(0);\n"
            "        System.out.print(\"Enter second number: \");\n"
            "        double b = sc.nextDouble();\n"
            "        switch (op) {\n"
            "            case '+': System.out.println(\"Result: \" + (a+b)); break;\n"
            "            case '-': System.out.println(\"Result: \" + (a-b)); break;\n"
            "            case '*': System.out.println(\"Result: \" + (a*b)); break;\n"
            "            case '/': System.out.println(b!=0 ? \"Result: \"+(a/b) : \"Cannot divide by zero\"); break;\n"
            "            default: System.out.println(\"Invalid operator\");\n"
            "        }\n"
            "    }\n}"
        )

    if "hello world" in p or "hello, world" in p:
        return (
            "public class Main {\n"
            "    public static void main(String[] args) {\n"
            "        System.out.println(\"Hello, World!\");\n"
            "    }\n}"
        )

    if re.search(r"\badd\b|\bsum\b", p) and re.search(r"\btwo\b|\b2\b", p):
        return wrap(
            "        System.out.print(\"Enter first number: \");\n"
            "        double a = sc.nextDouble();\n"
            "        System.out.print(\"Enter second number: \");\n"
            "        double b = sc.nextDouble();\n"
            "        System.out.println(\"Sum: \" + (a + b));"
        )

    if re.search(r"\beven\b|\bodd\b", p):
        return wrap(
            "        System.out.print(\"Enter a number: \");\n"
            "        int n = sc.nextInt();\n"
            "        System.out.println(n % 2 == 0 ? \"Even\" : \"Odd\");"
        )

    if "factorial" in p:
        return wrap(
            "        System.out.print(\"Enter a number: \");\n"
            "        int n = sc.nextInt();\n"
            "        long result = 1;\n"
            "        for (int i = 1; i <= n; i++) result *= i;\n"
            "        System.out.println(\"Factorial: \" + result);"
        )

    if "prime" in p:
        return wrap(
            "        System.out.print(\"Enter a number: \");\n"
            "        int n = sc.nextInt();\n"
            "        boolean prime = n >= 2;\n"
            "        for (int i = 2; i <= Math.sqrt(n); i++) if (n % i == 0) { prime = false; break; }\n"
            "        System.out.println(prime ? \"Prime\" : \"Not prime\");"
        )

    if "fibonacci" in p:
        return wrap(
            "        System.out.print(\"Enter number of terms: \");\n"
            "        int n = sc.nextInt();\n"
            "        int a = 0, b = 1;\n"
            "        for (int i = 0; i < n; i++) {\n"
            "            System.out.print(a + \" \");\n"
            "            int temp = a + b; a = b; b = temp;\n"
            "        }"
        )

    if re.search(r"print\s+(?:numbers?\s+)?(?:from\s+)?1\s+to\s+(\d+)", p):
        m = re.search(r"1\s+to\s+(\d+)", p)
        n = m.group(1) if m else "10"
        return wrap(
            f"        for (int i = 1; i <= {n}; i++)\n"
            "            System.out.println(i);"
        )

    if re.search(r"largest|maximum", p) and re.search(r"\btwo\b|\b2\b", p):
        return wrap(
            "        System.out.print(\"Enter first number: \");\n"
            "        double a = sc.nextDouble();\n"
            "        System.out.print(\"Enter second number: \");\n"
            "        double b = sc.nextDouble();\n"
            "        System.out.println(\"Largest: \" + (a > b ? a : b));"
        )

    if re.search(r"reverse\b", p) and "string" in p:
        return wrap(
            "        System.out.print(\"Enter a string: \");\n"
            "        String s = sc.next();\n"
            "        System.out.println(new StringBuilder(s).reverse());"
        )

    if "palindrome" in p:
        return wrap(
            "        System.out.print(\"Enter a string: \");\n"
            "        String s = sc.next();\n"
            "        String rev = new StringBuilder(s).reverse().toString();\n"
            "        System.out.println(s.equals(rev) ? \"Palindrome\" : \"Not a palindrome\");"
        )

    return None


# ---------------------------------------------------------------------------
# JAVASCRIPT TEMPLATES
# ---------------------------------------------------------------------------
def _javascript(p):
    if (
        "calculator" in p
        or ("arithmetic" in p or "operation" in p)
        and "switch" in p
    ):
        return (
            "const a = parseFloat(prompt('Enter first number:'));\n"
            "const op = prompt('Enter operator (+,-,*,/):')\n"
            "const b = parseFloat(prompt('Enter second number:'));\n"
            "let result;\n"
            "switch(op) {\n"
            "    case '+': result = a + b; break;\n"
            "    case '-': result = a - b; break;\n"
            "    case '*': result = a * b; break;\n"
            "    case '/': result = b !== 0 ? a/b : 'Cannot divide by zero'; break;\n"
            "    default: result = 'Invalid operator';\n"
            "}\n"
            "console.log('Result:', result);"
        )

    if "hello world" in p or "hello, world" in p:
        return "console.log('Hello, World!');"

    if re.search(r"\badd\b|\bsum\b", p) and re.search(r"\btwo\b|\b2\b", p):
        return (
            "const a = parseFloat(prompt('Enter first number:'));\n"
            "const b = parseFloat(prompt('Enter second number:'));\n"
            "console.log('Sum:', a + b);"
        )

    if re.search(r"\beven\b|\bodd\b", p):
        return (
            "const n = parseInt(prompt('Enter a number:'));\n"
            "console.log(n % 2 === 0 ? 'Even' : 'Odd');"
        )

    if "factorial" in p:
        return (
            "const n = parseInt(prompt('Enter a number:'));\n"
            "let result = 1;\n"
            "for (let i = 1; i <= n; i++) result *= i;\n"
            "console.log('Factorial:', result);"
        )

    if "fibonacci" in p:
        return (
            "const n = parseInt(prompt('Enter number of terms:'));\n"
            "let a = 0, b = 1;\n"
            "for (let i = 0; i < n; i++) {\n"
            "    process.stdout.write(a + ' ');\n"
            "    [a, b] = [b, a + b];\n"
            "}"
        )

    if "prime" in p:
        return (
            "const n = parseInt(prompt('Enter a number:'));\n"
            "let prime = n >= 2;\n"
            "for (let i = 2; i <= Math.sqrt(n); i++) if (n % i === 0) { prime = false; break; }\n"
            "console.log(prime ? 'Prime' : 'Not prime');"
        )

    if "palindrome" in p:
        return (
            "const s = prompt('Enter a string:');\n"
            "const rev = s.split('').reverse().join('');\n"
            "console.log(s === rev ? 'Palindrome' : 'Not a palindrome');"
        )

    if "reverse" in p and "string" in p:
        return (
            "const s = prompt('Enter a string:');\n"
            "console.log(s.split('').reverse().join(''));"
        )

    if re.search(r"largest|maximum", p) and re.search(r"\btwo\b|\b2\b", p):
        return (
            "const a = parseFloat(prompt('Enter first number:'));\n"
            "const b = parseFloat(prompt('Enter second number:'));\n"
            "console.log('Largest:', a > b ? a : b);"
        )

    return None


# ---------------------------------------------------------------------------
# HTML TEMPLATES
# ---------------------------------------------------------------------------
def _html(p):
    def page(title, body):
        return (
            f"<!DOCTYPE html>\n<html lang=\"en\">\n<head>\n"
            f"    <meta charset=\"UTF-8\">\n"
            f"    <meta name=\"viewport\" content=\"width=device-width, initial-scale=1.0\">\n"
            f"    <title>{title}</title>\n</head>\n<body>\n{body}\n</body>\n</html>"
        )

    if "hello world" in p:
        return page("Hello World", "    <h1>Hello, World!</h1>")

    if re.search(r"login\s*form|sign\s*in\s*form", p):
        return page("Login", (
            "    <form>\n"
            "        <h2>Login</h2>\n"
            "        <label>Username: <input type=\"text\" name=\"username\" required></label><br><br>\n"
            "        <label>Password: <input type=\"password\" name=\"password\" required></label><br><br>\n"
            "        <button type=\"submit\">Login</button>\n"
            "    </form>"
        ))

    if re.search(r"registration\s*form|signup\s*form|sign\s*up\s*form", p):
        return page("Register", (
            "    <form>\n"
            "        <h2>Register</h2>\n"
            "        <label>Name: <input type=\"text\" name=\"name\" required></label><br><br>\n"
            "        <label>Email: <input type=\"email\" name=\"email\" required></label><br><br>\n"
            "        <label>Password: <input type=\"password\" name=\"password\" required></label><br><br>\n"
            "        <button type=\"submit\">Register</button>\n"
            "    </form>"
        ))

    if re.search(r"contact\s*form", p):
        return page("Contact", (
            "    <form>\n"
            "        <h2>Contact Us</h2>\n"
            "        <label>Name: <input type=\"text\" name=\"name\" required></label><br><br>\n"
            "        <label>Email: <input type=\"email\" name=\"email\" required></label><br><br>\n"
            "        <label>Message:<br><textarea name=\"message\" rows=\"5\" cols=\"40\"></textarea></label><br><br>\n"
            "        <button type=\"submit\">Send</button>\n"
            "    </form>"
        ))

    if re.search(r"table\b", p) and re.search(r"html", p):
        return page("Table", (
            "    <table border=\"1\">\n"
            "        <tr><th>Name</th><th>Age</th><th>City</th></tr>\n"
            "        <tr><td>Alice</td><td>25</td><td>New York</td></tr>\n"
            "        <tr><td>Bob</td><td>30</td><td>London</td></tr>\n"
            "        <tr><td>Carol</td><td>22</td><td>Paris</td></tr>\n"
            "    </table>"
        ))

    if re.search(r"ordered\s*list|unordered\s*list|bullet\s*list", p):
        tag = "ol" if "ordered" in p and "unordered" not in p else "ul"
        return page("List", (
            f"    <{tag}>\n"
            "        <li>Item 1</li>\n"
            "        <li>Item 2</li>\n"
            "        <li>Item 3</li>\n"
            f"    </{tag}>"
        ))

    if re.search(r"navigation\s*bar|navbar|nav\s*bar", p):
        return page("Navbar", (
            "    <nav>\n"
            "        <a href=\"#\">Home</a> |\n"
            "        <a href=\"#\">About</a> |\n"
            "        <a href=\"#\">Services</a> |\n"
            "        <a href=\"#\">Contact</a>\n"
            "    </nav>"
        ))

    if re.search(r"image\b|img\b", p):
        return page("Image", "    <img src=\"image.jpg\" alt=\"Sample Image\" width=\"300\">")

    if re.search(r"hyperlink|anchor|link\b", p):
        return page("Link", "    <a href=\"https://www.example.com\">Click here</a>")

    if re.search(r"heading|header\b", p):
        return page("Headings", (
            "    <h1>Heading 1</h1>\n"
            "    <h2>Heading 2</h2>\n"
            "    <h3>Heading 3</h3>"
        ))

    if re.search(r"paragraph\b", p):
        return page("Paragraph", (
            "    <p>This is the first paragraph.</p>\n"
            "    <p>This is the second paragraph.</p>"
        ))

    return None


# ---------------------------------------------------------------------------
# CSS TEMPLATES
# ---------------------------------------------------------------------------
def _css(p):
    if re.search(r"center\b.*text|text.*center\b", p):
        return (
            "body {\n"
            "    display: flex;\n"
            "    justify-content: center;\n"
            "    align-items: center;\n"
            "    min-height: 100vh;\n"
            "    margin: 0;\n"
            "    font-family: Arial, sans-serif;\n"
            "}\n\n"
            "p {\n"
            "    text-align: center;\n"
            "}"
        )

    if re.search(r"button\b", p) and re.search(r"style|design|css", p):
        return (
            "button {\n"
            "    background-color: #4f8ef7;\n"
            "    color: white;\n"
            "    padding: 10px 20px;\n"
            "    border: none;\n"
            "    border-radius: 5px;\n"
            "    cursor: pointer;\n"
            "    font-size: 16px;\n"
            "}\n\n"
            "button:hover {\n"
            "    background-color: #3a7de0;\n"
            "}"
        )

    if re.search(r"navbar|navigation\s*bar", p):
        return (
            "nav {\n"
            "    background-color: #333;\n"
            "    padding: 10px;\n"
            "}\n\n"
            "nav a {\n"
            "    color: white;\n"
            "    text-decoration: none;\n"
            "    margin: 0 15px;\n"
            "    font-size: 16px;\n"
            "}\n\n"
            "nav a:hover {\n"
            "    color: #4f8ef7;\n"
            "}"
        )

    if re.search(r"card\b", p):
        return (
            ".card {\n"
            "    background: white;\n"
            "    border-radius: 10px;\n"
            "    box-shadow: 0 4px 12px rgba(0,0,0,0.1);\n"
            "    padding: 20px;\n"
            "    max-width: 300px;\n"
            "    margin: 20px auto;\n"
            "}"
        )

    if re.search(r"gradient\b", p):
        return (
            "body {\n"
            "    background: linear-gradient(135deg, #4f8ef7, #9b59b6);\n"
            "    min-height: 100vh;\n"
            "    margin: 0;\n"
            "}"
        )

    if re.search(r"responsive\b", p):
        return (
            "* { box-sizing: border-box; margin: 0; padding: 0; }\n\n"
            ".container {\n"
            "    width: 100%;\n"
            "    max-width: 1200px;\n"
            "    margin: 0 auto;\n"
            "    padding: 0 15px;\n"
            "}\n\n"
            "@media (max-width: 768px) {\n"
            "    .container { padding: 0 10px; }\n"
            "}"
        )

    if re.search(r"flex\b|flexbox\b", p):
        return (
            ".container {\n"
            "    display: flex;\n"
            "    justify-content: center;\n"
            "    align-items: center;\n"
            "    gap: 20px;\n"
            "    flex-wrap: wrap;\n"
            "}"
        )

    if re.search(r"grid\b", p):
        return (
            ".container {\n"
            "    display: grid;\n"
            "    grid-template-columns: repeat(3, 1fr);\n"
            "    gap: 20px;\n"
            "    padding: 20px;\n"
            "}"
        )

    return None


# ---------------------------------------------------------------------------
# SQL TEMPLATES
# ---------------------------------------------------------------------------
def _sql(p):
    if re.search(r"create\s+(?:a\s+)?(?:new\s+)?table", p):
        m = re.search(r"(?:table\s+(?:called\s+|named\s+|for\s+)?)(\w+)", p)
        name = m.group(1) if m and m.group(1).lower() not in ("a","the","new","called","named") else "employees"
        return (
            f"CREATE TABLE {name} (\n"
            "    id INT PRIMARY KEY AUTO_INCREMENT,\n"
            "    name VARCHAR(100) NOT NULL,\n"
            "    email VARCHAR(100) UNIQUE,\n"
            "    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP\n"
            ");"
        )

    if re.search(r"select\s+all|fetch\s+all|get\s+all|retrieve\s+all", p):
        m = re.search(r"from\s+(\w+)", p)
        table = m.group(1) if m else "table_name"
        return f"SELECT * FROM {table};"

    if re.search(r"insert\b", p):
        m = re.search(r"into\s+(\w+)", p)
        table = m.group(1) if m else "table_name"
        return (
            f"INSERT INTO {table} (name, email)\n"
            "VALUES ('John Doe', 'john@example.com');"
        )

    if re.search(r"\bupdate\b", p):
        m = re.search(r"update\s+(\w+)", p)
        table = m.group(1) if m else "table_name"
        return (
            f"UPDATE {table}\n"
            "SET name = 'Jane Doe'\n"
            "WHERE id = 1;"
        )

    if re.search(r"\bdelete\b", p):
        m = re.search(r"from\s+(\w+)", p)
        table = m.group(1) if m else "table_name"
        return f"DELETE FROM {table} WHERE id = 1;"

    if re.search(r"\bjoin\b", p):
        return (
            "SELECT e.name, d.department_name\n"
            "FROM employees e\n"
            "INNER JOIN departments d ON e.department_id = d.id;"
        )

    if re.search(r"count\b", p):
        m = re.search(r"from\s+(\w+)", p)
        table = m.group(1) if m else "table_name"
        return f"SELECT COUNT(*) FROM {table};"

    if re.search(r"order\s+by|sort\b", p):
        m = re.search(r"from\s+(\w+)", p)
        table = m.group(1) if m else "table_name"
        return f"SELECT * FROM {table} ORDER BY name ASC;"

    if re.search(r"where\b|filter\b", p):
        m = re.search(r"from\s+(\w+)", p)
        table = m.group(1) if m else "table_name"
        return f"SELECT * FROM {table} WHERE id = 1;"

    if re.search(r"drop\s+table", p):
        m = re.search(r"(?:drop\s+table\s+)(\w+)", p)
        table = m.group(1) if m else "table_name"
        return f"DROP TABLE IF EXISTS {table};"

    return None

# ---------------------------------------------------------------------------
# Main rule-based dispatcher
# ---------------------------------------------------------------------------
def _rule_based_generate(problem: str, language: str):
    p = problem.lower().strip()
    if language == "python":     return _python(p)
    if language == "java":       return _java(p)
    if language == "javascript": return _javascript(p)
    if language == "html":       return _html(p)
    if language == "css":        return _css(p)
    if language == "sql":        return _sql(p)
    return None


# ---------------------------------------------------------------------------
# Prompt builders and OpenRouter caller
# ---------------------------------------------------------------------------
def _build_generate_prompt(problem: str, language: str) -> str:
    hint = LANGUAGE_HINTS.get(language, "Return clear, working code.")
    return f"""You are an expert programming tutor. The user selected language: {language.upper()}.

USER PROBLEM: {problem}

Language guidance: {hint}

Follow this EXACT structure:

🔹 PROBLEM UNDERSTANDING
What is the user asking? Identify: Inputs, Outputs, Constraints.

🔹 LOGIC BUILDING
Step-by-step algorithm. Simple pseudocode.

🔹 SOLUTION CODE ({language.upper()})
Write complete, working {language} code. Add short inline comments on key lines.

🔹 CODE EXPLANATION
Explain each important line: what it does, why it is used, how it works.

🔹 CONTROL STRUCTURES USED
Identify if/else, loops used and why.

🔹 DATA HANDLING
Variables, data types, arrays/lists/objects used.

🔹 ERROR HANDLING
Possible invalid inputs and how the code handles them.

Keep explanations beginner-friendly. Focus on WHY, not just WHAT."""


def _call_openrouter(prompt: str, model: str = DEFAULT_MODEL, max_tokens: int = 1200) -> str:
    if not OPENROUTER_API_KEY:
        raise ConnectionError(
            "OPENROUTER_API_KEY is not configured. Add it to backend/.env or your environment."
        )

    headers = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
        "HTTP-Referer": OPENROUTER_SITE_URL,
        "X-Title": OPENROUTER_APP_NAME,
    }
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "max_tokens": max_tokens,
        "temperature": 0.2,
    }

    try:
        response = requests.post(
            OPENROUTER_URL,
            headers=headers,
            json=payload,
            timeout=OPENROUTER_TIMEOUT_SECONDS,
        )
    except requests.exceptions.ConnectionError as exc:
        raise ConnectionError("Cannot reach OpenRouter. Check your internet connection.") from exc
    except requests.exceptions.Timeout as exc:
        raise TimeoutError(
            f"OpenRouter did not respond within {OPENROUTER_TIMEOUT_SECONDS} seconds."
        ) from exc

    if not response.ok:
        raise RuntimeError(
            f"OpenRouter returned HTTP {response.status_code}: {response.text[:300]}"
        )

    data = response.json()
    try:
        return data["choices"][0]["message"]["content"].strip()
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("OpenRouter returned an unexpected response format.") from exc


def _clean_code(raw: str) -> str:
    fence = re.search(r"```[\w]*\n?([\s\S]*?)```", raw)
    if fence:
        return fence.group(1).strip()
    lines, clean, started = raw.splitlines(), [], False
    skip = ("here","sure","of course","output:","result:","code:","this is",
            "below is","the following","note:","i have","i've","as requested")
    for line in lines:
        if not started:
            if not line.strip() or line.strip().lower().startswith(skip):
                continue
            started = True
        clean.append(line)
    return "\n".join(clean).strip()


def _build_explain_prompt(code: str, language: str) -> str:
    return (
        f"Explain this {language} code line by line.\n"
        f"Format: Line 1 → explanation\n\n"
        f"{code}"
    )


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
def generate_code(problem: str, language: str, model: str = DEFAULT_MODEL) -> str:
    """
    Generate code with structured teaching output.
    Priority: Rule-based template → OpenRouter
    """
    rule_result = _rule_based_generate(problem.strip(), language.strip().lower())
    if rule_result:
        return rule_result

    prompt = _build_generate_prompt(problem, language)
    return _call_openrouter(prompt, model, max_tokens=OPENROUTER_GENERATE_MAX_TOKENS)


def explain_code(code: str, language: str, model: str = DEFAULT_MODEL) -> str:
    """
    Explain code line by line with deep concept teaching.
    Uses OpenRouter.
    """
    detected = detect_language(code)
    lang = detected if detected != "unknown" else language

    prompt = f"""You are an expert programming tutor explaining {lang.upper()} code to a beginner.

CODE TO EXPLAIN:
{code}

Follow this EXACT structure:

🔹 LANGUAGE: {lang.upper()}

🔹 CODE OVERVIEW
One sentence: what does this program do?

🔹 LINE-BY-LINE EXPLANATION
For every line use this format:
Line N: [the line]
→ What it does: [simple explanation]
→ Concept: [variable / function / loop / condition / etc.]
→ Why used: [reason this is needed]

🔹 LOGIC FLOW
How the program executes from start to finish.

🔹 KEY CONCEPTS USED
List each concept and explain it simply.

🔹 EXPECTED OUTPUT
What does this program print or produce?

🔹 COMMON MISTAKES
What beginners often get wrong with this type of code.

🔹 SUMMARY
One sentence: what does this code achieve?

Use simple student-friendly language. Explain WHY, not just WHAT."""

    return _call_openrouter(prompt, model, max_tokens=OPENROUTER_EXPLAIN_MAX_TOKENS)


# ---------------------------------------------------------------------------
# CONCEPT EXPLANATIONS — imported from concepts.py
# ---------------------------------------------------------------------------
from concepts import CONCEPTS


def _find_concept(topic: str, language: str) -> str | None:
    """Look up a concept in the CONCEPTS dictionary. Fuzzy match on topic."""
    lang = language.lower()
    if lang not in CONCEPTS:
        lang = "python"  # default

    topic_lower = topic.lower().strip()
    lang_concepts = CONCEPTS[lang]

    # Exact match first
    if topic_lower in lang_concepts:
        return lang_concepts[topic_lower]

    # Partial match
    for key, value in lang_concepts.items():
        if key in topic_lower or topic_lower in key:
            return value

    # Keyword match
    keywords = topic_lower.split()
    for key, value in lang_concepts.items():
        if any(kw in key for kw in keywords):
            return value

    return None


def _build_concept_prompt(topic: str, language: str) -> str:
    lang_note = f" in {language}" if language != "general" else ""
    return (
        f"Explain the programming concept '{topic}'{lang_note} to a beginner student.\n\n"
        f"Use exactly this structure:\n"
        f"Definition: what it is in one sentence\n"
        f"Syntax: how to write it\n"
        f"How it works: step by step\n"
        f"When to use: practical situations\n"
        f"Example: small working code example with output\n\n"
        f"Use simple words. Be concise."
    )


def explain_concept(topic: str, language: str, model: str = DEFAULT_MODEL) -> str:
    """
    Explain a programming concept deeply.
    Priority: Rule-based (instant) → OpenRouter
    """
    # 1. Rule-based lookup (instant, no API needed)
    result = _find_concept(topic, language)
    if result:
        return result

    # 2. OpenRouter for unknown/complex concepts
    lang_note = f" in {language}" if language not in ("general", "") else ""
    prompt = f"""You are an expert programming tutor. Explain the concept: "{topic}"{lang_note}

Follow this EXACT structure:

📌 DEFINITION
What is {topic}? One clear sentence.

📝 SYNTAX
How to write it in code.

⚙️ HOW IT WORKS
Step-by-step explanation.

✅ WHEN TO USE
Practical situations where you need this.

💡 EXAMPLE
A small, complete, working code example.

📤 OUTPUT
What the example produces.

🌍 REAL-LIFE ANALOGY
Compare to something from daily life.

⚠️ COMMON MISTAKES
What beginners usually get wrong.

✅ SUMMARY
One sentence conclusion.

Use simple beginner-friendly language."""

    return _call_openrouter(prompt, model, max_tokens=OPENROUTER_CONCEPT_MAX_TOKENS)
