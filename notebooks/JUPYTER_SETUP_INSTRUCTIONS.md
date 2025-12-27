# Getting Started with Jupyter Notebooks in VSCode

**Complete setup guide for this project - takes ~5 minutes!**

This guide shows you how to set up a proper Python virtual environment and run Jupyter notebooks in VSCode.

---

## Why Virtual Environment?

This project uses a **virtual environment (venv)** to:
- Keep dependencies isolated from your system Python
- Ensure consistent package versions
- Follow Python best practices
- Avoid conflicts with other projects

**This is the professional way to work with Python projects!**

---

## 🚀 Step-by-Step Setup

### Step 1: Install VSCode Extensions

1. Open VSCode
2. Go to Extensions (`Ctrl+Shift+X`)
3. Install these extensions:
   - **"Python"** by Microsoft
   - **"Jupyter"** by Microsoft

---

### Step 2: Open Project in VSCode

```bash
# Navigate to the project directory (wherever you cloned/downloaded it)
cd control_mobile_robots
code .
```

Or simply:
- Right-click the project folder in File Explorer (Windows) or Finder (Mac)
- Select "Open with Code"

---

### Step 3: Create Virtual Environment

Open terminal in VSCode (`` Ctrl+` ``) and run:

```bash
# Create virtual environment
python -m venv venv
```

**What this does:**
- Creates a `venv` folder in your project
- Gives you an isolated Python environment
- Only need to do this **ONCE**

---

### Step 4: Activate Virtual Environment

**Windows (PowerShell):**
```bash
.\venv\Scripts\activate
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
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

### Step 5: Install Dependencies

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

### Step 6: Configure VSCode to Use Virtual Environment

**Method 1: Automatic (Recommended)**
1. Press `Ctrl+Shift+P`
2. Type: "**Python: Select Interpreter**"
3. Choose: `./venv/Scripts/python.exe` (Windows) or `./venv/bin/python` (Mac/Linux)
4. VSCode remembers this choice!

**Method 2: Via Settings**
1. Create/open `.vscode/settings.json` in your project
2. Add:
```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/Scripts/python.exe",
    "python.terminal.activateEnvironment": true
}
```

---

### Step 7: Verify Installation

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

### Step 8: Open Your First Notebook

1. Navigate to: `notebooks/module_2_robot_models/`
2. Click: `01_differential_drive.ipynb`
3. VSCode will open the notebook
4. Click "**Select Kernel**" (top-right)
5. Choose "**Python Environments**"
6. Select your **venv** interpreter: `./venv/Scripts/python.exe`
7. Run cells with `Shift+Enter`

---

## ✅ Setup Checklist

- [ ] Python and Jupyter extensions installed in VSCode
- [ ] Created venv folder (only once)
- [ ] Activated venv (terminal shows `(venv)`)
- [ ] Installed requirements
- [ ] Selected venv interpreter in VSCode
- [ ] Ran `quick_test.py` successfully
- [ ] Opened a notebook and selected venv kernel
- [ ] Can run notebook cells

---

## 🔄 Daily Workflow

**Every time you work on the project:**

1. Open VSCode
2. Open terminal (`` Ctrl+` ``)
3. Activate venv:
   ```bash
   .\venv\Scripts\activate
   ```
4. Work on notebooks/code
5. Deactivate when done (optional):
   ```bash
   deactivate
   ```

**Note:** If you configured VSCode settings correctly, it will auto-activate venv for you!

---

## 💡 Using Jupyter Notebooks in VSCode

### Running Code
- **Run single cell**: Click ▶️ play button, or press `Shift+Enter`
- **Run all cells**: Click "Run All" at the top
- **Run and stay on cell**: Press `Ctrl+Enter`
- **Restart kernel**: Click 🔄 restart button if needed

### Useful Features
1. **Markdown cells**: Write notes using Markdown
2. **Variables panel**: Click "Variables" button to see all variables
3. **Outline view**: See notebook structure in left sidebar
4. **IntelliSense**: Auto-completion works because venv is configured!

### Keyboard Shortcuts
- `Shift+Enter`: Run current cell and move to next
- `Ctrl+Enter`: Run current cell and stay on it
- `A`: Insert cell above
- `B`: Insert cell below
- `DD`: Delete cell
- `M`: Convert to Markdown
- `Y`: Convert to Code

---

## 🛠️ Troubleshooting

### Problem: `venv\Scripts\activate` not recognized (Windows PowerShell)

**Solution:** Enable script execution (run ONCE as Administrator)
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

Then try activating again:
```bash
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

### Problem: VSCode not finding packages in notebooks

**Solution:** Select the correct kernel
1. Open a notebook
2. Click "Select Kernel" (top-right)
3. Choose "Python Environments"
4. Select `./venv/Scripts/python.exe` (your venv Python)
5. Try running cells again

---

### Problem: "No kernel found"

**Solution:**
1. Make sure Jupyter extension is installed
2. Make sure venv is created and activated
3. Run `pip install jupyter ipykernel` in venv
4. Restart VSCode
5. Select venv kernel when opening notebook

---

### Problem: Plots don't show in notebooks

**Solution:** Add this at the top of your notebook:
```python
%matplotlib inline
```

---

### Problem: Interactive widgets don't work

**Solution:** Install ipywidgets (should already be in requirements.txt):
```bash
pip install ipywidgets
```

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

## 📚 Understanding Virtual Environments

### What is venv?
- A folder containing an isolated Python installation
- Has its own `pip`, packages, and Python executable
- Completely separate from system Python

### Where are packages installed?
```
venv/
├── Scripts/          # Python executable, pip (Windows)
│   ├── python.exe
│   └── pip.exe
└── Lib/
    └── site-packages/  # All installed packages here!
        ├── numpy/
        ├── matplotlib/
        ├── jupyter/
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

## 🎯 Benefits of Using venv

1. **Clean imports** - Only packages you installed
2. **Faster autocomplete** - VSCode knows what's available
3. **No conflicts** - Won't break other Python projects
4. **Easy sharing** - Others can use `requirements.txt`
5. **Professional** - This is how real Python projects work!
6. **Reproducible** - Same environment on different machines

---

## 📖 Learning Path

### Start Here:
1. **Module 2: Robot Models** ← Most visual and intuitive
   - `01_differential_drive.ipynb` - Start here!
   - `02_unicycle_model.ipynb` (coming soon)

### Then:
2. **Module 1: PID Control** (coming soon)
3. **Module 3: State-Space Control** (coming soon)
4. **Module 4: Advanced Control Design** (coming soon)

---

## 💡 Pro Tips

### Auto-activate venv in VSCode terminals
Add to `.vscode/settings.json`:
```json
{
    "python.defaultInterpreterPath": "${workspaceFolder}/venv/Scripts/python.exe",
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

### Update a specific package
```bash
pip install --upgrade numpy
```

### Use different Python versions
```bash
# Use specific Python version
python3.9 -m venv venv39
python3.11 -m venv venv311
```

---

## 📚 Additional Resources

- [Jupyter in VSCode docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [Python Control library docs](https://python-control.readthedocs.io/)
- [NumPy tutorial](https://numpy.org/doc/stable/user/quickstart.html)
- [Matplotlib tutorials](https://matplotlib.org/stable/tutorials/index.html)
- [Virtual Environments in Python](https://docs.python.org/3/tutorial/venv.html)

---

## 🎓 Next Steps

Once you're comfortable with the differential drive notebook:

1. Try modifying the code (change velocities, simulation time, etc.)
2. Complete the challenge problems at the end
3. Experiment with different parameters
4. Move to the next notebook
5. Start building your own simulations!

---

**You're all set! Start learning! 🤖📚**
