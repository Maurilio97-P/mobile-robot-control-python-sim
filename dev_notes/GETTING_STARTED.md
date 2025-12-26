# Getting Started with Jupyter Notebooks in VSCode

## 🚀 Quick Setup (5 minutes)

### Step 1: Install Python Extension
1. Open VSCode
2. Go to Extensions (Ctrl+Shift+X)
3. Search for **"Jupyter"**
4. Install **"Jupyter"** by Microsoft
5. Also install **"Python"** by Microsoft (if not already installed)

### Step 2: Install Dependencies

Open a terminal in VSCode (Ctrl+`) and run:

```bash
# Navigate to project folder
cd C:\E80\TC3\Repos\Projects\control_mobile_robots

# Install requirements
pip install -r requirements.txt

# Install project in development mode (optional but recommended)
pip install -e .
```

### Step 3: Open Your First Notebook

1. In VSCode, navigate to: `notebooks/module_2_robot_models/`
2. Click on `01_differential_drive.ipynb`
3. VSCode will open the notebook

### Step 4: Select Python Kernel

When you open the notebook:
1. Click "**Select Kernel**" in the top-right
2. Choose "**Python Environments**"
3. Select your Python installation (e.g., `Python 3.9.x`)

### Step 5: Run Code!

- **Run a single cell**: Click the ▶️ play button, or press `Shift+Enter`
- **Run all cells**: Click "Run All" at the top
- **Restart kernel**: Click the 🔄 restart button if needed

---

## 📋 Checklist

✅ Jupyter extension installed
✅ Python extension installed
✅ Dependencies installed (`pip install -r requirements.txt`)
✅ Opened a `.ipynb` file
✅ Selected Python kernel
✅ Ran your first cell!

---

## 🎓 Learning Path

### Start Here:
1. **Module 2: Robot Models** ← Most visual and intuitive
   - `01_differential_drive.ipynb` - Start here!
   - `02_unicycle_model.ipynb` (coming soon)

### Then:
2. **Module 1: PID Control** (coming soon)
3. **Module 3: State-Space Control** (coming soon)
4. **Module 4: Advanced Control Design** (coming soon)

---

## 🔧 Troubleshooting

### Problem: "No kernel found"
**Solution:** Make sure Python is installed and added to PATH. Restart VSCode.

### Problem: Import errors (e.g., `ModuleNotFoundError`)
**Solution:**
```bash
pip install -r requirements.txt
```

### Problem: Plots don't show
**Solution:** Make sure you have `%matplotlib inline` at the top of your notebook cells

### Problem: Interactive widgets don't work
**Solution:** Install ipywidgets:
```bash
pip install ipywidgets
jupyter nbextension enable --py widgetsnbextension
```

---

## 💡 Tips for Using Jupyter in VSCode

1. **Markdown cells**: Write notes using Markdown (like this file!)
2. **Code cells**: Write and run Python code
3. **Shift+Enter**: Run current cell and move to next
4. **Ctrl+Enter**: Run current cell and stay on it
5. **Variables panel**: Click "Variables" button to see all variables
6. **Outline view**: See notebook structure in left sidebar

---

## 🎯 Next Steps

Once you're comfortable with the differential drive notebook:

1. Try modifying the code (change velocities, simulation time, etc.)
2. Complete the challenge problems at the end
3. Move to the next notebook
4. Start building your own simulations!

---

## 📚 Resources

- [Jupyter in VSCode docs](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
- [Python Control library docs](https://python-control.readthedocs.io/)
- [NumPy tutorial](https://numpy.org/doc/stable/user/quickstart.html)
- [Matplotlib tutorials](https://matplotlib.org/stable/tutorials/index.html)

---

**Happy Learning! 🤖**
