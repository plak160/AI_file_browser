# Project Setup Guide

## Prerequisites

- Python 3.8+ installed on your system
- tkinter installed system-wide (usually comes with Python installation)

## Virtual Environment Setup with System tkinter

### 1. Create Virtual Environment

Create a new virtual environment in your project directory:

```bash
python3 -m venv venv
```

### 2. Activate Virtual Environment

**On Linux/macOS:**
```bash
source venv/bin/activate
```

**On Windows:**
```bash
venv\Scripts\activate
```

### 3. Link System tkinter to Virtual Environment

Since tkinter is often not available in virtual environments, you need to link it from your system Python installation.

#### Method 1: Using --system-site-packages (Recommended)

If you haven't created the venv yet, create it with system site packages:

```bash
python3 -m venv --system-site-packages venv
```

#### Method 2: Manual Linking (Alternative)

If you already have a venv without system packages, you can manually link tkinter:

**On Linux/macOS:**
```bash
# Find your system Python tkinter location
python3 -c "import tkinter; print(tkinter.__file__)"

# Create symbolic links in your venv
ln -s /usr/lib/python3.x/lib-dynload/_tkinter.cpython-3x-x86_64-linux-gnu.so venv/lib/python3.x/lib-dynload/
ln -s /usr/lib/python3.x/tkinter venv/lib/python3.x/site-packages/
```

**On Windows:**
```cmd
# Find system tkinter location
python -c "import tkinter; print(tkinter.__file__)"

# Copy tkinter files to venv site-packages
xcopy "C:\Python3x\Lib\tkinter" "venv\Lib\site-packages\tkinter" /E /I
copy "C:\Python3x\DLLs\_tkinter.pyd" "venv\DLLs\"
copy "C:\Python3x\DLLs\tcl86t.dll" "venv\DLLs\"
copy "C:\Python3x\DLLs\tk86t.dll" "venv\DLLs\"
```

### 4. Verify tkinter Installation

Test if tkinter works in your virtual environment:

```bash
python -c "import tkinter; print('tkinter works!')"
```

### 5. Install Project Dependencies

Install the required packages:

```bash
pip install -r requirements.txt
```

## Running the Application

With your virtual environment activated:

```bash
python gui_classificator.py
```

## Troubleshooting

### tkinter Import Error

If you get `ModuleNotFoundError: No module named '_tkinter'`:

1. **Install tkinter system-wide:**
   ```bash
   # Ubuntu/Debian
   sudo apt-get install python3-tk
   
   # CentOS/RHEL/Fedora
   sudo yum install tkinter
   # or
   sudo dnf install python3-tkinter
   
   # macOS (with Homebrew)
   brew install python-tk
   ```

2. **Recreate virtual environment with system packages:**
   ```bash
   deactivate
   rm -rf venv
   python3 -m venv --system-site-packages venv
   source venv/bin/activate
   ```

### Permission Issues

If you encounter permission issues when creating symbolic links:

```bash
# Run with sudo (Linux/macOS)
sudo ln -s [source] [destination]
```

### Python Version Mismatch

Ensure your virtual environment uses the same Python version as your system:

```bash
# Check system Python version
python3 --version

# Check venv Python version
python --version
```

## Development

### Activate Environment
```bash
source venv/bin/activate  # Linux/macOS
# or
venv\Scripts\activate     # Windows
```

### Deactivate Environment
```bash
deactivate
```

### Update Dependencies
```bash
pip freeze > requirements.txt
```

## Project Structure

```
projekt/
├── venv/                 # Virtual environment
├── main.py              # Main application file
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## Notes

- Always activate your virtual environment before running the application
- If you move the project, you may need to recreate the virtual environment
- System tkinter linking ensures GUI components work properly across different environments
