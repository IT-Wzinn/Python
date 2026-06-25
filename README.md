<div align="center">
  <img src=".vscode/py.png" alt="Python Learning" width="750px" />

  # 🐍 Python Learning Repository

  *From fundamentals to data structures — a structured self-study journey in Python.*

  <br/>

  ![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=flat-square&logo=python&logoColor=white)
  ![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)
  ![Status](https://img.shields.io/badge/Status-In%20Progress-orange?style=flat-square)
  ![Stars](https://img.shields.io/github/stars/?style=flat-square&color=yellow)
</div>

---

## 📋 Table of Contents

- [About](#-about)
- [Video Tutorial](#-video-tutorial)
- [Repository Structure](#-repository-structure)
- [Syntax Basics — Based](#-syntax-basics--based)
- [Object-Oriented Programming — OOP](#-object-oriented-programming--oop)
- [Data Structures & Algorithms — DSA](#️-data-structures--algorithms--dsa)
- [How to Use](#-how-to-use)
- [License](#-license)

---

## 📖 About

This repository documents my personal learning path in Python — from core syntax and OOP principles to fundamental data structures and algorithms. Each folder is organized by topic, with clean, commented code files that serve as both practice exercises and reference notes.

> **Mục tiêu:** Xây dựng nền tảng Python vững chắc, từ cú pháp cơ bản đến tư duy giải thuật — phục vụ định hướng AI Engineering.

---

## 🎥 Video Tutorial

<div align="center">
  <a href="https://www.youtube.com/watch?v=ix9cRaBkVe0" target="_blank">
    <img src=".vscode/thumbnail.jpg" alt="Watch the Python Tutorial" width="560px" style="border-radius: 8px;" />
  </a>
  <br/>
  <em>▶ Click to watch the full Python tutorial on YouTube</em>
</div>

---

## 📂 Repository Structure

```
Python/
├── .vscode/
│   ├── 1.webp … 7.webp      ← Illustration images
│   ├── py.png               ← Python logo / banner
│   ├── thumbnail.jpg        ← YouTube video thumbnail
│   └── settings.json
│
├── Based/                   ← Core syntax & built-in types
│   ├── Notes.py
│   ├── main.py
│   └── test.py
│
├── OOP/                     ← Object-Oriented Programming
│   ├── 1 KeThua.py
│   ├── 2 Da Hinh.py
│   ├── 3 Dong Goi.py
│   └── 4 Truu Tuong.py
│
└── DSA/                     ← Data Structures & Algorithms
    ├── 1 List.py
    ├── 2 Stack.py
    ├── 3 Queue.py
    └── 4. Hash Tables.py
```

---

## 🐍 Syntax Basics — Based

> Covers the essential building blocks of Python: types, I/O, control flow, collections, and modules.

<div align="center">
  <img src=".vscode/1.webp" alt="Python Basics" width="660px" />
</div>

| # | Topic | Details |
|---|-------|---------|
| 1 | **Data Types** | `str`, `int`, `float`, `bool`, type casting |
| 2 | **I/O** | `input()`, `print()`, f-strings, `sep`, `end` |
| 3 | **Conditionals** | `if`, `elif`, `else` |
| 4 | **Loops** | `for` (range, enumerate), `while`, `break`, `continue` |
| 5 | **String** | `find()`, `index()`, `upper()`, `lower()`, `strip()`, `replace()`, `split()`, `in` |
| 6 | **List** | `append`, `insert`, `extend`, `remove`, `pop`, `sort`, `reverse` |
| 7 | **Tuple** | Immutable sequences, packing/unpacking, type casting |
| 8 | **Set** | `add`, `update`, `remove`, `discard`, union/intersection/difference |
| 9 | **Dictionary** | Key-value pairs, `get`, `keys`, `values`, `items`, `update`, `pop` |
| 10 | **Modules** | `import`, `from ... import`, `from ... import *` |

```python
# Quick demo — f-string & list comprehension
name = "Vinh"
scores = [8, 9, 7, 10]
avg = sum(scores) / len(scores)
print(f"Hello {name}! Your average score is {avg:.1f}")
# Output: Hello Vinh! Your average score is 8.5
```

<div align="center">
  <img src=".vscode/2.webp" alt="Python Collections" width="660px" />
</div>

---

## 🧱 Object-Oriented Programming — OOP

> The four pillars of OOP implemented in Python with practical, real-world examples.

<div align="center">
  <img src=".vscode/3.webp" alt="OOP in Python" width="660px" />
</div>

| # | File | Concept | Description |
|---|------|---------|-------------|
| 1 | `1 KeThua.py` | **Inheritance** | Parent/child classes, `super()`, method inheritance |
| 2 | `2 Da Hinh.py` | **Polymorphism** | Method overriding, duck typing |
| 3 | `3 Dong Goi.py` | **Encapsulation** | `public`, `_protected`, `__private`, getters & setters |
| 4 | `4 Truu Tuong.py` | **Abstraction** | `ABC`, `@abstractmethod`, interface-like design |

```python
# Quick demo — Inheritance & Polymorphism
from abc import ABC, abstractmethod

class Animal(ABC):
    @abstractmethod
    def speak(self): pass

class Dog(Animal):
    def speak(self): return "Woof!"

class Cat(Animal):
    def speak(self): return "Meow!"

for animal in [Dog(), Cat()]:
    print(animal.speak())
```

<div align="center">
  <img src=".vscode/4.webp" alt="OOP Concepts" width="660px" />
</div>

---

## 🗄️ Data Structures & Algorithms — DSA

> Core data structures implemented from first principles using Python's built-in tools.

<div align="center">
  <img src=".vscode/5.webp" alt="Data Structures" width="660px" />
</div>

| # | File | Structure | Key Operations |
|---|------|-----------|---------------|
| 1 | `1 List.py` | **Array / List** | Access, insert, delete, traverse — O(1) to O(n) |
| 2 | `2 Stack.py` | **Stack (LIFO)** | `push` / `pop` / `peek` using `list` |
| 3 | `3 Queue.py` | **Queue (FIFO)** | `enqueue` / `dequeue` using `collections.deque` |
| 4 | `4. Hash Tables.py` | **Hash Table** | Key-value mapping, frequency counting using `dict` |

```python
# Quick demo — Stack & Queue
from collections import deque

stack = []
stack.append(1); stack.append(2); stack.append(3)
print("Stack pop:", stack.pop())       # 3 — LIFO

queue = deque()
queue.append("a"); queue.append("b"); queue.append("c")
print("Queue dequeue:", queue.popleft())  # a — FIFO
```

<div align="center">
  <img src=".vscode/6.webp" alt="Algorithms" width="660px" />
</div>

<div align="center">
  <img src=".vscode/7.webp" alt="DSA Overview" width="660px" />
</div>

---

## 🚀 How to Use

**1. Clone the repository**
```bash
git clone https://github.com/<your-username>/Python.git
cd Python
```

**2. Make sure Python 3 is installed**
```bash
python --version   # Should be 3.x
```

**3. Run any file directly**
```bash
# Examples
python Based/Notes.py
python OOP/1\ KeThua.py
python DSA/2\ Stack.py
```

**4. Recommended editor**

Open the repo in [VS Code](https://code.visualstudio.com/) — workspace settings are already included in `.vscode/settings.json`.

---

## 📜 License

This project is licensed under the [MIT License](LICENSE).

---

<div align="center">
  <sub>Built with ❤️ as part of a self-study journey toward AI Engineering.</sub>
</div>
