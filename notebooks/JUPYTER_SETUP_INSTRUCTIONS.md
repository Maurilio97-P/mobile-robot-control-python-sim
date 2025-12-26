# Jupyter Setup Instructions (Quick Start)

This project is designed to be run **entirely from Jupyter notebooks**.  
No virtual environment is required.

⏱️ **Setup time:** ~5 minutes

---

## 🚀 Quick Setup (Jupyter Only)

### 1️⃣ Install Required VSCode Extensions

1. Open **VSCode**
2. Go to **Extensions** (`Ctrl+Shift+X`)
3. Install:
   - **Python** (by Microsoft)
   - **Jupyter** (by Microsoft)

Restart VSCode if prompted.

---

### 2️⃣ Open the Project Folder

```bash
cd C:\E80\TC3\Repos\Projects\mobile-robot-control-python-sim
code .
````

---

### 3️⃣ Install Dependencies (Simple pip install)

Open a terminal in VSCode (`Ctrl + ``) and run:

```bash
pip install -r requirements.txt
```

(Optional but recommended if the project uses local imports)

```bash
pip install -e .
```

**This installs:**

* NumPy
* SciPy
* Matplotlib
* Python Control (`control`)
* Jupyter & ipywidgets

---

### 4️⃣ Open Your First Notebook

1. Go to:

   ```
   notebooks/module_2_robot_models/
   ```
2. Open:

   ```
   01_differential_drive.ipynb
   ```

---

### 5️⃣ Select Python Kernel

When the notebook opens:

1. Click **“Select Kernel”** (top-right)
2. Choose **Python Environments**
3. Select your installed Python version
   (e.g. `Python 3.9.x`, `Python 3.10.x`, etc.)

---

### 6️⃣ Run the Notebook

* Run a cell: `Shift + Enter`
* Run all cells: **Run All**
* Restart kernel if needed: 🔄

If plots appear and no import errors show up — you’re good.

---

## ✅ Verification Checklist

* [ ] Python extension installed
* [ ] Jupyter extension installed
* [ ] `pip install -r requirements.txt` completed
* [ ] Notebook opens without errors
* [ ] Kernel selected
* [ ] Cells run successfully

---

## 🎓 Suggested Learning Order

### Start Here

**Module 2 – Robot Models**

* `01_differential_drive.ipynb` ← start here
* `02_unicycle_model.ipynb` (coming soon)

### Then

* Module 1 – PID Control (coming soon)
* Module 3 – State-Space Control (coming soon)
* Module 4 – Advanced Control Design (coming soon)

---

## 🛠️ Troubleshooting

### Problem: `ModuleNotFoundError`

```bash
pip install -r requirements.txt
```

Restart VSCode after installing.

---

### Problem: "No kernel found"

* Make sure Python is installed
* Restart VSCode
* Reopen the notebook

---

### Problem: Plots not showing

Add this at the top of the notebook:

```python
%matplotlib inline
```

---

### Problem: Widgets not working

```bash
pip install ipywidgets
```

Restart VSCode and re-run the notebook.

---

## 💡 Notes

* No virtual environment is required for this setup
* This setup is ideal for:

  * Learning
  * Visualization
  * Rapid experimentation
* Advanced users can still use `venv` if they want, but it is **not required**

---

## 📚 References

* VSCode Jupyter Docs: [https://code.visualstudio.com/docs/datascience/jupyter-notebooks](https://code.visualstudio.com/docs/datascience/jupyter-notebooks)
* Python Control Library: [https://python-control.readthedocs.io/](https://python-control.readthedocs.io/)
* NumPy Quickstart: [https://numpy.org/doc/stable/user/quickstart.html](https://numpy.org/doc/stable/user/quickstart.html)
* Matplotlib Tutorials: [https://matplotlib.org/stable/tutorials/](https://matplotlib.org/stable/tutorials/)

---

**You’re ready. Open the notebook and start simulating robots 🤖**
