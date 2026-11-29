# 08. Strings Deep Dive

This folder explores advanced string manipulation in Python: indexing and slicing, essential built-in string methods, immutable behavior, advanced f-string formatting, and character-level encoding with ASCII.

---

## 📌 Topics Overview

### 1. Indexing & Slicing
- **Zero-based Indexing**: Positive indices count from left (`0` to `n - 1`), negative indices count from right (`-1`, `-2`).
  ```python
  text = "Python"
  text[0]   # 'P'
  text[-1]  # 'n'
  ```
- **Slicing Syntax (`string[start:stop:step]`)**:
  - `start`: Inclusive starting index.
  - `stop`: Non-inclusive ending index.
  - `step`: Interval between characters (negative step reverses the string, e.g., `text[::-1]`).

### 2. Core String Methods
- **`.split(delimiter)`**: Splits a string into a list of strings by whitespace or a specific delimiter:
  ```python
  "a,b,c".split(",")  # ['a', 'b', 'c']
  ```
- **`delimiter.join(list)`**: Merges a list of strings into a single string with the delimiter:
  ```python
  "-".join(['2026', '11', '29'])  # '2026-11-29'
  ```
- **`.strip()`**: Trims leading and trailing whitespace or custom characters.
- **`.replace(old, new)`**: Returns a copy with all occurrences of `old` replaced by `new`.
- **`.find(sub)`**: Returns the first matching index of `sub`, or `-1` if not found.
- **Case Helpers**: `.upper()`, `.lower()`, `.title()`, `.isupper()`, `.islower()`.

### 3. Advanced f-strings
- Beyond basic variable injection, f-strings evaluate expressions, formatting alignments, and precision:
  ```python
  pi = 3.14159
  print(f"{pi:.2f}")       # '3.14' (decimal precision)
  print(f"{'User':<10}")   # Left-aligned with 10 padding characters
  ```

### 4. String Immutability
- Strings in Python **cannot be changed in place**.
  ```python
  s = "hello"
  s[0] = "H"  # Raises TypeError: 'str' object does not support item assignment
  ```
- Every string method returns a **new string**; original variables remain untouched unless reassigned.

### 5. The `in` Keyword
- Quickly tests for substring existence, returning `True` or `False`:
  ```python
  "cat" in "scattered"  # True
  "@" in "user@test.com" # True
  ```

### 6. Character Codes (`ord()` and `chr()`)
- **`ord(char)`**: Converts a single character to its ASCII/Unicode numerical integer code (e.g., `ord('A')` $\rightarrow$ `65`).
- **`chr(code)`**: Converts an integer code back to its character representation (e.g., `chr(65)` $\rightarrow$ `'A'`).

---

## 🎯 Challenges & Solutions

### 🔹 Challenge 1: Name Parser & Initials Generator (`challenge1.py`)
- **Objective:** Take a user's full name and extract:
  1. First, middle, and last names separately.
  2. Uppercase initials in dot notation (e.g., `"R.K.S."`).
  3. The entire name formatted in Title Case.
- **My Solution:**
  ```python
  user_name = input("Enter your full name: ")
  print(f"Name: {user_name}")

  split_name = user_name.split()

  first_name = split_name[0]
  middle_name = split_name[1]
  last_name = split_name[2]

  print(f"First Name: {first_name}")
  print(f"Middle Name: {middle_name}")
  print(f"Last Name: {last_name}")
  print(f"Initials: {first_name[0].upper()}.{middle_name[0].upper()}.{last_name[0].upper()}.")
  print(f"Title Case: {user_name.title()}")
  ```
- **What I Learned & How I Solved It:**
  - Used `.split()` to tokenize multi-word strings into indexed components.
  - Combined first-character indexing (`first_name[0]`) with `.upper()` and string formatting to produce neat initials.
  - Leveraged `.title()` to automatically enforce proper capitalization across every word.

---

### 🔹 Challenge 2: URL Component Parser (`challenge2.py`)
- **Objective:** Break a complete web URL into its constituent parts without using any external library:
  - Protocol (e.g., `https`), Domain, Path, and Query parameters (as key-value pairs).
- **My Solution:**
  ```python
  url = "https://shop.tab47.com/items/list?category=books&sort=price"
  print(f"url = {url}")

  protocol = url.split("://")[0]
  domain = url.split("://")[1].split("/")[0]
  path = "/" + "/".join(url.split("?")[0].split("/")[3:])
  query_params = url.split("?")[-1].split("&")

  print(f"Protocol: {protocol}")
  print(f"Domain: {domain}")
  print(f"Path: {url.split('/')[-2]}/{url.split('/')[-2]}/")
  print(f"Query:")
  for param in query_params:
      print(f"  {param.replace('=', ' = ')}")
  ```
- **What I Learned & How I Solved It:**
  - Applied chained `.split()` calls with custom delimiters (`"://"`, `"/"`, `"?"`, `"&"`) to isolate structured segments.
  - Understood how standard URLs follow strict delimiter hierarchies that can be decomposed using pure string operations.

---

### 🔹 Challenge 3: Caesar Cipher Cryptographic Engine (`challenge3.py`)
- **Objective:** Build an encoder and decoder implementing a classic Caesar cipher with a specified shift value:
  - Shift alphabetic characters with wrap-around (`z + 1` $\rightarrow$ `a`).
  - Preserve letter casing.
  - Leave non-alphabetical characters (numbers, punctuation, whitespace) unchanged.
  - Verify complete round-trip reversibility (`decode(encode(text)) == text`).
- **My Solution:**
  ```python
  def encode(text, shift):
      encoded_text = ""
      for char in text:
          if char.isupper():
              code = ord(char) + shift
              if code > ord('Z'):
                  code -= 26
              encoded_text += chr(code)
          elif char.islower():
              code = ord(char) + shift
              if code > ord('z'):
                  code -= 26
              encoded_text += chr(code)
          else:
              encoded_text += char
      return encoded_text

  def decode(text, shift):
      decoded_text = ""
      for char in text:
          if char.isupper():
              code = ord(char) - shift
              if code < ord('A'):
                  code += 26
              decoded_text += chr(code)
          elif char.islower():
              code = ord(char) - shift
              if code < ord('a'):
                  code += 26
              decoded_text += chr(code)
          else:
              decoded_text += char
      return decoded_text

  text = "Hello this is Atif Zafar, this message is very secret!"
  shift = 3

  encoded_text = encode(text, shift)
  decoded_text = decode(encoded_text, shift)

  print(f"Original: {text}")
  print(f"Encoded:  {encoded_text}")
  print(f"Decoded:  {decoded_text}")
  ```
- **What I Learned & How I Solved It:**
  - Mastered character-level ASCII math using `ord()` and `chr()`.
  - Solved the alphabet boundary wrap-around problem with modular shifting (`code -= 26` / `code += 26`).
  - Maintained lossless text preservation by checking `.isupper()` and `.islower()`, keeping punctuation and spaces intact.
