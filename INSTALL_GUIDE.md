# Installation Guide for Helmet Detection System

## Prerequisites
- Python 3.8 or higher installed on your system
- pip (Python package installer) - usually comes with Python

## Step-by-Step Installation

### Step 1: Open Terminal/Command Prompt
- Press `Win + R`, type `cmd`, and press Enter
- OR open PowerShell
- Navigate to your project directory:
  ```bash
  cd "H:\My college Project\Helmet-Detection-System"
  ```

### Step 2: Create a Virtual Environment (Recommended)
This keeps your project dependencies isolated from other Python projects.

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# For Command Prompt:
venv\Scripts\activate

# For PowerShell:
venv\Scripts\Activate.ps1
```

If you get an execution policy error in PowerShell, run:
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Step 3: Upgrade pip (Optional but Recommended)
```bash
python -m pip install --upgrade pip
```

### Step 4: Install Requirements
```bash
pip install -r requirements.txt
```

This will install all the required packages:
- Flask (web framework)
- flask-cors (CORS support)
- ultralytics (YOLO11 model)
- Pillow (image processing)
- opencv-python (computer vision)
- numpy (numerical computing)
- torch & torchvision (PyTorch for deep learning)

### Step 5: Verify Installation
Check if packages are installed:
```bash
pip list
```

You should see all the packages listed above.

## Alternative: Install Without Virtual Environment
If you prefer not to use a virtual environment (not recommended):

```bash
pip install -r requirements.txt
```

## Troubleshooting

### Issue: "pip is not recognized"
**Solution**: Make sure Python is installed and added to PATH. Reinstall Python and check "Add Python to PATH" during installation.

### Issue: "No module named 'torch'"
**Solution**: PyTorch installation might take time. If it fails, install PyTorch separately:
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cu118
```

### Issue: "Microsoft Visual C++ 14.0 or greater is required"
**Solution**: Install Microsoft C++ Build Tools from: https://visualstudio.microsoft.com/visual-cpp-build-tools/

### Issue: Out of memory during installation
**Solution**: Some packages (especially torch) are large. Ensure you have:
- At least 5GB free disk space
- Stable internet connection
- Consider installing packages one by one if needed

## Quick Start After Installation

1. Make sure your model file exists at: `runs/best.pt`
2. Run the application:
   ```bash
   python app.py
   ```
3. Open browser and go to: `http://localhost:5000`

## Notes
- First-time installation may take 10-15 minutes depending on your internet speed
- PyTorch and Ultralytics are large packages (~2-3GB total)
- If you have a GPU, PyTorch will automatically use it for faster inference

