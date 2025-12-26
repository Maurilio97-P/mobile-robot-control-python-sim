# 🚀 Setup Instructions (With Virtual Environment)

**Recommended setup for this project - takes 3 minutes!**

---

## Step-by-Step Setup

### 1️⃣ Open Project in VSCode

```bash
cd C:\E80\TC3\Repos\Projects\control_mobile_robots
code .
```

---

### 2️⃣ Create Virtual Environment

Open terminal in VSCode (`` Ctrl+` ``) and run:

```bash
# Create virtual environment
python -m venv venv
```

**What this does:**
- Creates a `venv` folder in your project
- Gives you an isolated Python environment
- Only need to do this ONCE

---

### 3️⃣ Activate Virtual Environment

**Windows:**
```bash
.\venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

**You should see:** `(venv)` appear in your terminal:
```
(venv) C:\...\control_mobile_robots>
```

---

### 4️⃣ Install Dependencies

With venv activated:

```bash
pip install -r requirements.txt
```

**This installs:**
- NumPy, SciPy, Matplotlib
- Python Control library
- Jupyter and ipywidgets
- Everything needed for the project

**Takes:** ~1-2 minutes depending on internet speed

---

### 5️⃣ Configure VSCode to Use Virtual Environment

**Method 1: Automatic (Recommended)**
1. Press `Ctrl+Shift+P`
2. Type: "**Python: Select Interpreter**"
3. Choose: `./venv/Scripts/python.exe` (or `./venv/bin/python` on Mac/Linux)
4. VSCode remembers this choice!

**Method 2: Via Settings**
1. Open `.vscode/settings.json` in your project
2. Add:
```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/Scripts/python.exe"
}
```

---

### 6️⃣ Verify Installation

Run the test script:

```bash
python examples/quick_test.py
```

**Expected output:**
```
✅ NumPy installed: ...
✅ Matplotlib installed: ...
✅ SciPy installed: ...
✅ Python Control installed: ...
✅ DifferentialDriveRobot imported successfully
🎉 All tests passed!
```

---

### 7️⃣ Open Your First Notebook

1. Navigate to: `notebooks/module_2_robot_models/`
2. Click: `01_differential_drive.ipynb`
3. VSCode will open the notebook
4. Click "**Select Kernel**" (top-right)
5. Choose your **venv** Python interpreter
6. Run cells with `Shift+Enter`

---

## ✅ Verification Checklist

- [ ] Created venv folder (only once)
- [ ] Activated venv (terminal shows `(venv)`)
- [ ] Installed requirements
- [ ] Selected venv interpreter in VSCode
- [ ] Ran `quick_test.py` successfully
- [ ] Opened a notebook and can run cells

---

## 🔄 Daily Workflow

**Every time you work on the project:**

1. Open VSCode
2. Open terminal
3. Activate venv:
   ```bash
   .\venv\Scripts\activate
   ```
4. Work on notebooks/code
5. Deactivate when done:
   ```bash
   deactivate
   ```

**Note:** VSCode can auto-activate venv for you! No need to manually activate if configured.

---

## 🛠️ Troubleshooting

### Problem: `venv\Scripts\activate` not recognized
**Windows PowerShell Issue:**
```powershell
# Run this ONCE as Administrator
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

# Then try activating again
.\venv\Scripts\activate
```

**Alternative (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

---

### Problem: "No module named 'numpy'" even after pip install
**Solution:** Make sure venv is activated!
```bash
# Check if venv is active (should see "(venv)")
# If not, activate:
.\venv\Scripts\activate

# Then install again:
pip install -r requirements.txt
```

---

### Problem: VSCode not finding packages
**Solution:** Select the correct interpreter
1. `Ctrl+Shift+P`
2. "Python: Select Interpreter"
3. Choose `./venv/Scripts/python.exe`
4. Restart VSCode

---

### Problem: Want to start fresh
**Solution:** Delete and recreate venv
```bash
# Deactivate first
deactivate

# Delete old venv
rmdir /s venv       # Windows
rm -rf venv         # Mac/Linux

# Create new one
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
```

---

## 📚 Understanding What's Happening

### What is venv?
- A folder containing an isolated Python installation
- Has its own `pip`, packages, and Python executable
- Completely separate from system Python

### Where are packages installed?
```
venv/
├── Scripts/          # Python executable, pip
│   ├── python.exe
│   └── pip.exe
└── Lib/
    └── site-packages/  # All installed packages here!
        ├── numpy/
        ├── matplotlib/
        └── ...
```

### How does VSCode know to use it?
- You selected `venv/Scripts/python.exe` as the interpreter
- VSCode uses THIS Python for:
  - Running scripts
  - Jupyter notebooks
  - IntelliSense/autocomplete
  - Terminal activation

---

## 🎯 Benefits You'll Notice

1. **Clean imports** - Only packages you installed
2. **Faster autocomplete** - VSCode knows what's available
3. **No conflicts** - Won't break other Python projects
4. **Easy sharing** - Others can use `requirements.txt`
5. **Professional** - This is how real projects work!

---

## 💡 Pro Tips

### Auto-activate venv in VSCode terminals
Add to `.vscode/settings.json`:
```json
{
    "python.terminal.activateEnvironment": true
}
```

### See installed packages
```bash
pip list
```

### Freeze exact versions (for sharing)
```bash
pip freeze > requirements.txt
```

### Use different Python versions
```bash
# Use specific Python version
python3.9 -m venv venv39
python3.11 -m venv venv311
```

---

**You're all set! Start learning! 🤖📚**
