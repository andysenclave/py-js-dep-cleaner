# Node Modules Cleaner (py-js-dep-cleaner)

## 🧼 Overview

`py-js-dep-cleaner` is a lightweight and efficient Python-based tool to recursively detect and delete all `node_modules` folders from a given directory. These folders often contain thousands of files that take up considerable disk space and clutter developer workspaces.

---

## 💼 Business Use Case

### Problem

In JavaScript-based development environments (especially Node.js), every project typically includes a `node_modules` directory that stores all dependencies. These folders:

- Are large (hundreds of MBs to several GBs per project)
- Get duplicated across projects
- Are not required for version control
- Can become stale and unnecessary over time

### Solution

This tool offers a quick and safe way to reclaim disk space and keep your development machine tidy by deleting these unused `node_modules` folders.

### Target Users

- **Frontend/Backend Developers**: Regularly work on multiple JS/TS projects
- **DevOps Engineers**: Manage build and test environments with Node-based dependencies
- **QA Engineers**: Frequently clone multiple repositories for testing
- **System Administrators**: Need to automate cleanups on shared workspaces
- **Students & Hobbyists**: Who experiment with many npm projects and want to clean them up

---

## 🚀 Features

- 🔍 Recursively finds all `node_modules` folders
- 🧹 Deletes them with confirmation and safety
- 💯 Unit tested with 100% coverage
- 🧾 Clear documentation and logging
- 🖥️ Minimal dependencies – works on any platform with Python 3.7+

---

## 🛠️ Installation & Setup

### Requirements

- Python 3.7 or higher

### Installation Steps

1. **Clone the Repository**

   ```bash
   git clone https://github.com/your-username/py-js-dep-cleaner.git
   cd py-js-dep-cleaner
   ```

2. **(Optional) Create a Virtual Environment**

   ```bash
   python3 -m venv venv
   source venv/bin/activate  # or venv\Scripts\activate on Windows
   ```

3. **Install Dependencies**

   ```bash
   pip install -r requirements.txt
   ```

   > Note: This app currently has no external dependencies; `requirements.txt` can be empty or omitted.

---

## 🧪 Running the App

### Basic Usage

```bash
python main.py <path-to-directory>
```

### Example

```bash
python main.py /Users/johndoe/Projects
```

This will list and delete all `node_modules` directories inside `/Users/johndoe/Projects` recursively.

---

## ✅ Running Unit Tests

```bash
python -m unittest test_cleaner.py
```

All tests are located in `test_cleaner.py` and ensure 100% coverage for the logic.

---

## 📁 Project Structure

```
py-js-dep-cleaner/
├── cleaner.py          # Core logic for finding and deleting folders
├── main.py             # Entry point for the app
├── test_cleaner.py     # Unit tests
└── README.md           # Documentation
```

---

## 📌 Best Practices

- Run the tool **only on folders you trust** to avoid unintended deletions.
- For automation, you can create a cron job or script to run this periodically.
- You may also integrate it into pre-commit hooks for cleanup before pushing code.

---

## 🤝 Contributions

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📝 License

MIT License. See `LICENSE` file for more details.
