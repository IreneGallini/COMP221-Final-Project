## Setup

### First time setup 

This creates a private Python environment for the project and installs pandas into it.

**Mac / Linux**
```bash
git clone <repo-url>
cd COMP221-Final-Project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

**Windows (PowerShell)**
```powershell
git clone <repo-url>
cd COMP221-Final-Project
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> If you use Anaconda and your prompt shows `(base)`, run `conda deactivate` first.

### Every time you work on the project

Each new terminal window needs the environment activated again. You do not need to reinstall anything.

**Mac / Linux**
```bash
cd COMP221-Final-Project
source .venv/bin/activate
python knapsack.py
```

**Windows (PowerShell)**
```powershell
cd COMP221-Final-Project
.venv\Scripts\Activate.ps1
python knapsack.py
```
