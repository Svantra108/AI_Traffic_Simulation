# Setup Guide — Traffic Light Simulation

## What You Need

- **Python 3** (3.8 or higher)
- **Tkinter** (Python's built-in GUI library — needs a separate install on Linux)
- An IDE or text editor to write and run the code

---

## Part 1 — Installing Python and Tkinter

### On Fedora Linux (your system)

Python 3 is already installed on Fedora by default. You only need to install Tkinter separately, as Fedora does not bundle it with Python.

Open a terminal and run:

```bash
sudo dnf install python3-tkinter
```

To verify everything is working:

```bash
python3 --version
python3 -c "import tkinter; print('Tkinter OK')"
```

If the second command prints `Tkinter OK`, you are ready to go.

---

### On Windows

Python is not installed on Windows by default. You need to install it manually.

**Step 1 — Download Python**

Go to [https://www.python.org/downloads/](https://www.python.org/downloads/) and download the latest Python 3 installer.

**Step 2 — Run the installer**

> ⚠️ On the very first screen of the installer, tick the checkbox that says **"Add Python to PATH"** before clicking Install Now. If you miss this, Python will not be recognised in the terminal.

Tkinter is **included automatically** in the official Windows Python installer — you do not need to install it separately.

**Step 3 — Verify the installation**

Open Command Prompt (`Win + R` → type `cmd` → Enter) and run:

```cmd
python --version
python -c "import tkinter; print('Tkinter OK')"
```

Both should succeed.

---

## Part 2 — Setting Up in PyCharm (Fedora / Your System)

> **Note:** PyCharm is the JetBrains IDE for Python — it has the same layout and shortcuts as Rider, which you already use. Rider itself cannot run Python.

### Step 1 — Install PyCharm Community Edition

The Community Edition is completely free.

**Option A — Flatpak (recommended, easiest):**

```bash
flatpak install flathub com.jetbrains.PyCharm-Community
```

**Option B — JetBrains Toolbox (same as how you might manage Rider):**

Download JetBrains Toolbox from [https://www.jetbrains.com/toolbox-app/](https://www.jetbrains.com/toolbox-app/), install it, and then install PyCharm Community from inside the Toolbox app.

**Option C — Direct download:**

Go to [https://www.jetbrains.com/pycharm/download/](https://www.jetbrains.com/pycharm/download/), choose Community, download the `.tar.gz`, extract it, and run `bin/pycharm.sh`.

---

### Step 2 — Create a New Project

1. Open PyCharm.
2. Click **New Project** on the welcome screen.
3. Choose a folder for your project (e.g. `~/Projects/traffic-sim`).
4. Under **Python Interpreter**, make sure it says something like `Python 3.x (system)` or points to `/usr/bin/python3`.
5. Click **Create**.

---

### Step 3 — Add the Script

1. In the **Project** panel on the left, right-click your project folder.
2. Select **New → Python File**.
3. Name it `traffic_sim` (PyCharm adds `.py` automatically).
4. Paste the full code into the file.

---

### Step 4 — Run the Script

**Option A — Right-click method:**

Right-click anywhere inside the editor and select **Run 'traffic_sim'**.

**Option B — Green play button:**

Click the green ▶ button in the top-right toolbar.

**Option C — Terminal inside PyCharm:**

Open the built-in terminal (`Alt + F12`) and run:

```bash
python3 traffic_sim.py
```

The simulation window should appear immediately.

---

### Troubleshooting on Fedora / PyCharm

**Tkinter not found error:**

```bash
sudo dnf install python3-tkinter
```

Then restart PyCharm.

**PyCharm does not see the system Python:**

Go to `File → Settings → Project → Python Interpreter`, click the gear icon, choose **Add Interpreter → System Interpreter**, and select `/usr/bin/python3`.

---

## Part 3 — Setting Up in VS Code (Windows)

### Step 1 — Install VS Code

Download from [https://code.visualstudio.com/](https://code.visualstudio.com/) and install it. Default options are fine.

---

### Step 2 — Install the Python Extension

1. Open VS Code.
2. Click the **Extensions** icon on the left sidebar (looks like four squares), or press `Ctrl + Shift + X`.
3. Search for **Python** (published by Microsoft).
4. Click **Install**.

---

### Step 3 — Open or Create Your Project Folder

1. Go to `File → Open Folder`.
2. Create a new folder somewhere (e.g. `C:\Users\YourName\traffic-sim`) and open it.
3. In the Explorer panel on the left, click the **New File** icon and name it `traffic_sim.py`.
4. Paste the full code into the file.

---

### Step 4 — Select the Python Interpreter

VS Code needs to know which Python installation to use.

1. Press `Ctrl + Shift + P` to open the Command Palette.
2. Type **Python: Select Interpreter** and press Enter.
3. Choose the Python 3.x option from the list (usually shows the version number and path).

If no interpreter appears, Python was not installed correctly or was not added to PATH — go back to Part 1 and reinstall Python, making sure to tick **Add Python to PATH**.

---

### Step 5 — Run the Script

**Option A — Play button:**

Once a `.py` file is open, a **▶ Run Python File** button appears in the top-right corner. Click it.

**Option B — Terminal:**

Open the terminal in VS Code with `` Ctrl + ` `` and run:

```cmd
python traffic_sim.py
```

The simulation window will open.

---

### Troubleshooting on Windows / VS Code

**`python` is not recognised as a command:**

Python was not added to PATH during installation. Either reinstall Python and tick the PATH checkbox, or manually add `C:\Users\YourName\AppData\Local\Programs\Python\Python3x\` to your system PATH via Environment Variables.

**Window opens and immediately closes:**

This usually means there is a syntax error in the script. Check the terminal output in VS Code for the error message.

**Tkinter error on Windows:**

Tkinter is bundled with the official Python Windows installer. If you see a tkinter import error, you likely installed Python from the Microsoft Store instead of python.org. Uninstall it and reinstall from [https://www.python.org/downloads/](https://www.python.org/downloads/).

---

## Quick Reference

| Task | Fedora (Terminal) | Windows (Command Prompt) |
|---|---|---|
| Check Python version | `python3 --version` | `python --version` |
| Test Tkinter | `python3 -c "import tkinter"` | `python -c "import tkinter"` |
| Run the script | `python3 traffic_sim.py` | `python traffic_sim.py` |
| Install Tkinter | `sudo dnf install python3-tkinter` | Included with Python installer |
