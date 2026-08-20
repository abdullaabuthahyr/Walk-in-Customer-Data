# Walk-in-Customer-Data

A simple desktop application for managing Walk-In Customer information using Python, Tkinter, and SQLite.

## Features

- Customer information management
- Local SQLite database storage
- User-friendly Tkinter interface
- Image support using Pillow
- Lightweight and easy to set up

## Requirements

- Python 3.10 or newer
- Tkinter (usually included with Python)
- Pillow

---

# Installation

## Option 1: Using uv (Recommended)

### Install uv

```bash
pip install uv
```

### Clone the repository

```bash
git clone https://github.com/<username>/Walk-in-Customer-Data.git
cd Walk-in-Customer-Data
```

### Install dependencies

```bash
uv sync
```

### Run the application

```bash
uv run python main.py
```

---

## Option 2: Using pip

### Clone the repository

```bash
git clone https://github.com/<username>/Walk-in-Customer-Data.git
cd Walk-in-Customer-Data
```

### Create a virtual environment

#### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

#### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Run the application

```bash
python main.py
```

---

## Dependencies

The project currently uses the following external package:

```txt
Pillow
```

Install manually if needed:

```bash
pip install Pillow
```

---
