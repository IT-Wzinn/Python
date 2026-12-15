<p align="center">
  <img src="assets/images/python_learning_hero.png" alt="Python Learning Repository Hero Banner" width="840" />
</p>

<h1 align="center">🐍 Python Learning Repository</h1>

<p align="center">
  <em>From core syntax and object-oriented design to data structures — a structured self-study journey toward AI Engineering.</em>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python 3.x" />
  <img src="https://img.shields.io/badge/Focus-Based%20%C2%B7%20OOP%20%C2%B7%20DSA-FFD43B?style=for-the-badge&logoColor=111111" alt="Based OOP DSA" />
  <img src="https://img.shields.io/badge/License-MIT-3FB950?style=for-the-badge" alt="License MIT" />
  <img src="https://img.shields.io/badge/Status-In%20Progress-58A6FF?style=for-the-badge" alt="In Progress" />
</p>

<p align="center">
  <a href="#-about">About</a> •
  <a href="#-learning-roadmap">Roadmap</a> •
  <a href="#-repository-structure">Structure</a> •
  <a href="#-01-syntax-basics--based">Based</a> •
  <a href="#-02-object-oriented-programming--oop">OOP</a> •
  <a href="#-03-data-structures--algorithms--dsa">DSA</a> •
  <a href="#-video-tutorial">Tutorial</a> •
  <a href="#-getting-started">Getting Started</a>
</p>

---

## 📖 About

This repository documents my structured self-study path in Python — progressing step by step from **core language syntax** (`Based/`) to the **four pillars of Object-Oriented Programming** (`OOP/`) and **fundamental Data Structures & Algorithms** (`DSA/`). Every module contains runnable, heavily commented Python scripts and practical problem-solving patterns designed to serve as both hands-on practice and quick-reference notes.

---

## 🧭 Learning Roadmap

<p align="center">
  <img src="assets/gifs/repo_roadmap_banner.gif" alt="Python Learning Roadmap Animation" width="820" />
</p>

| Track | Folder | Core Focus | Key Takeaways |
| :---: | :--- | :--- | :--- |
| **01** | [`Based/`](Based/) | Syntax & Built-in Types | Data types, I/O, control flow, strings, `list`, `tuple`, `set`, `dict`, modules |
| **02** | [`OOP/`](OOP/) | Object-Oriented Design | Inheritance, Polymorphism (Duck Typing & Dunder methods), Encapsulation (`@property`), Abstraction (`ABC`) |
| **03** | [`DSA/`](DSA/) | Data Structures & Patterns | Two Pointers, Sliding Window, Prefix Sum, Stack (LIFO), Queue (FIFO / BFS), Hash Tables |
| **04** | *Next Up* | AI Engineering | Numerical computing, data pipelines, machine learning & LLM engineering |

---

## 📂 Repository Structure

```text
Python/
├── assets/
│   ├── images/
│   │   ├── python_learning_hero.png       ← Repository hero banner
│   │   ├── python_based_cheatsheet.png    ← Syntax & collections visual cheatsheet
│   │   ├── oop_four_pillars.png           ← 4 pillars of OOP isometric visual
│   │   └── dsa_structures_blueprint.png   ← List, Stack, Queue & Hash Table blueprint
│   └── gifs/
│       ├── repo_roadmap_banner.gif        ← Animated 4-stage learning roadmap
│       ├── oop_pillars_motion.gif         ← Animated OOP code & behavior walkthrough
│       ├── dsa_stack_queue_motion.gif     ← Live LIFO Stack & FIFO Queue motion
│       └── dsa_hash_table_motion.gif      ← Live Hash Table O(1) hashing & lookup
│
├── .vscode/
│   ├── 1.webp … 7.webp                    ← Python ecosystem illustration cards
│   ├── py.png                             ← Python emblem asset
│   ├── thumbnail.jpg                      ← YouTube course thumbnail
│   └── settings.json                      ← Workspace VS Code configuration
│
├── Based/                                 ← 01. Core syntax & built-in collections
│   ├── Notes.py
│   ├── main.py
│   └── test.py
│
├── OOP/                                   ← 02. Four pillars of OOP in Python
│   ├── 1 KeThua.py                        ← Inheritance
│   ├── 2 Da Hinh.py                       ← Polymorphism
│   ├── 3 Dong Goi.py                      ← Encapsulation
│   └── 4 Truu Tuong.py                    ← Abstraction
│
└── DSA/                                   ← 03. Data Structures & Algorithms
    ├── 1 List.py                          ← Arrays, 2D matrices & array patterns
    ├── 2 Stack.py                         ← LIFO Stack & Monotonic Stack
    ├── 3 Queue.py                         ← FIFO Queue, BFS & Sliding Window Max
    └── 4. Hash Tables.py                  ← dict, set, Two Sum & Frequency Counting
```

---

## 🐍 01. Syntax Basics — `Based/`

> Essential building blocks of Python covered in [`Based/Notes.py`](Based/Notes.py): primitive types, formatted I/O, control flow, collection semantics, and module imports.

<p align="center">
  <img src="assets/images/python_based_cheatsheet.png" alt="Python Syntax Basics Visual Cheatsheet" width="820" />
</p>

| # | Topic | Key Concepts & Methods Covered |
| :---: | :--- | :--- |
| 1 | **Data Types & Casting** | `str`, `int`, `float`, `bool`, explicit casting (`str()`, `int()`) |
| 2 | **I/O & Formatting** | `input()`, `print()`, `f-strings`, `sep`, `end` |
| 3 | **Conditionals** | Branching logic with `if`, `elif`, `else` |
| 4 | **Loops** | `for` (`range()`, `enumerate()`), `while`, `break`, `continue` |
| 5 | **Strings** | `find()` (returns `-1`) vs `index()` (raises error), `in`, `upper()`, `strip()`, `replace()`, `split()` |
| 6 | **Lists** | Mutable sequences: `append()`, `insert()`, `extend()`, `remove()`, `pop()`, `clear()`, `sort()`, `reverse()`, slicing `[1:4]` |
| 7 | **Tuples** | Immutable sequences, single-item `(10,)`, packing/unpacking `a, b, c = my_tuple`, indirect conversion via `list()` |
| 8 | **Sets** | Unique unordered elements: `set()` (vs `{}` for `dict`), `add()`, `update()`, `remove()` vs `discard()`, `union`, `intersection`, `difference` |
| 9 | **Dictionaries** | Key-value mapping: `dict()`, bracket access vs safe `.get(key, default)`, `keys()`, `values()`, `items()`, `update()`, `pop()`, `popitem()` |
| 10 | **Modules** | `import module`, `from module import name`, `from module import *` |

---

## 🧱 02. Object-Oriented Programming — `OOP/`

> The four pillars of OOP implemented in Python with real-world domain models (`NhanVien`, `HinhHoc`, `TaiKhoanNganHang`, `HinhThucThanhToan`) and test cases.

<p align="center">
  <img src="assets/images/oop_four_pillars.png" alt="The Four Pillars of OOP in Python" width="820" />
</p>

| # | File | Pillar | Key Implementation Details |
| :---: | :--- | :--- | :--- |
| 1 | [`1 KeThua.py`](OOP/1%20KeThua.py) | **Inheritance** *(Kế Thừa)* | Base class `NhanVien` → subclasses `LapTrinhVien` & `QuanLy`; `super().__init__()`, `super().hien_thi_thong_tin()`, and method overriding (`tinh_luong()`) |
| 2 | [`2 Da Hinh.py`](OOP/2%20Da%20Hinh.py) | **Polymorphism** *(Đa Hình)* | Duck Typing (`tao_am_thanh()` with `Vit`, `Cho`, `Meo`), method overriding (`HinhVuong`, `HinhTron`), and operator overloading (`Diem2D.__add__`, `__str__`) |
| 3 | [`3 Dong Goi.py`](OOP/3%20Dong%20Goi.py) | **Encapsulation** *(Đóng Gói)* | Access levels in `TaiKhoanNganHang`: `public`, `_protected`, `__private` (name-mangling protection), traditional getters/setters & Pythonic `@property` |
| 4 | [`4 Truu Tuong.py`](OOP/4%20Truu%20Tuong.py) | **Abstraction** *(Trừu Tượng)* | `HinhThucThanhToan(ABC)` with `@abstractmethod xu_ly_thanh_toan()`, valid subclasses (`ThanhToanTienMat`, `ThanhToanTheNganHang`), and `TypeError` guard on incomplete subclasses |

<p align="center">
  <img src="assets/gifs/oop_pillars_motion.gif" alt="Animated OOP 4 Pillars Walkthrough" width="820" />
</p>

---

## 📊 03. Data Structures & Algorithms — `DSA/`

> Core data structures built using Python's native primitives (`list`, `collections.deque`, `dict`, `set`, `Counter`, `defaultdict`), paired with classic interview patterns.

<p align="center">
  <img src="assets/images/dsa_structures_blueprint.png" alt="DSA Core Data Structures Blueprint" width="820" />
</p>

| # | File | Structure | Core Operations & Time Complexity | Algorithm Patterns Included |
| :---: | :--- | :--- | :--- | :--- |
| 1 | [`1 List.py`](DSA/1%20List.py) | **Array / List** | Index access `O(1)` · Append `O(1)` · Insert/Delete/Search `O(n)` | **Two Pointers** (`reverse_array`), **Sliding Window** (`max_sum_subarray`), **Prefix Sum**, safe 2D matrix comprehension |
| 2 | [`2 Stack.py`](DSA/2%20Stack.py) | **Stack (LIFO)** | `append()` push `O(1)` · `pop()` `O(1)` · `[-1]` peek `O(1)` (`list` / `deque`) | **Valid Parentheses** matching (`({[]})`), **Monotonic Stack** (`next_greater_element` in `O(n)`) |
| 3 | [`3 Queue.py`](DSA/3%20Queue.py) | **Queue (FIFO)** | `deque.append()` `O(1)` · `deque.popleft()` `O(1)` *(avoids `list.pop(0)` `O(n)` trap)* | **BFS Level Order** tree traversal, **Monotonic Queue** (`max_sliding_window` in `O(n)`) |
| 4 | [`4. Hash Tables.py`](DSA/4.%20Hash%20Tables.py) | **Hash Table** | Insert, Lookup `.get()`, Delete, Membership `in` — average `O(1)` (`dict` & `set`) | **Two Sum**, **Frequency Counting** (`Counter`), **Grouping Anagrams** (`defaultdict(list)`) |

### ⚡ Interactive Motion Previews

<p align="center">
  <img src="assets/gifs/dsa_stack_queue_motion.gif" alt="Animated Stack LIFO vs Queue FIFO Operations" width="820" />
  <br/>
  <sub><strong>Stack (LIFO) vs Queue (FIFO):</strong> Synchronized push/pop and enqueue/dequeue animations powered by <code>list</code> &amp; <code>collections.deque</code>.</sub>
</p>

<br/>

<p align="center">
  <img src="assets/gifs/dsa_hash_table_motion.gif" alt="Animated Hash Table Hashing and O(1) Lookup" width="820" />
  <br/>
  <sub><strong>Hash Table (<code>dict</code>):</strong> Key hashing into buckets, unique-key overwrite, and instant <code>O(1)</code> lookup via <code>.get()</code>.</sub>
</p>

---

## 🎥 Video Tutorial

<p align="center">
  <a href="https://www.youtube.com/watch?v=ix9cRaBkVe0" target="_blank">
    <img src=".vscode/thumbnail.jpg" alt="Watch the full Python tutorial on YouTube" width="560" />
  </a>
  <br/>
  <sub>▶ <strong>Click the thumbnail above to watch the full Python tutorial on YouTube</strong></sub>
</p>

---

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/IT-Wzinn/Python.git
cd Python
```

### 2. Verify Python 3 installation

```bash
# Windows (Python Launcher)
py --version

# macOS / Linux (or Windows PATH)
python --version
```

> Expected output: **Python 3.x**

### 3. Run any module directly

```bash
# Syntax Basics
python Based/Notes.py

# Object-Oriented Programming (quote paths containing spaces)
python "OOP/1 KeThua.py"
python "OOP/2 Da Hinh.py"
python "OOP/3 Dong Goi.py"
python "OOP/4 Truu Tuong.py"

# Data Structures & Algorithms
python "DSA/1 List.py"
python "DSA/2 Stack.py"
python "DSA/3 Queue.py"
python "DSA/4. Hash Tables.py"
```

### 4. Recommended Editor

Open the workspace in **VS Code** — workspace preferences are preconfigured in [`.vscode/settings.json`](.vscode/settings.json).

---

<p align="center">
  <sub>Built with ❤️ by <a href="https://github.com/IT-Wzinn">IT-Wzinn</a> — a structured Python self-study journey toward AI Engineering.</sub>
</p>
