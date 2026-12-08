# Troubleshooting Manim Cue Extension in VS Code

**Date:** 2026-12-08  
**Project:** D:\1_ProjDir\03_Manim  
**Environment:** Windows 11, VS Code, Python 3.12.10

---

## Problem Summary

The **Manim Cue** VS Code extension (by Benjamin Hackl, `behackl.manim-cue`) was installed but did not work. The extension showed no preview, timeline, or video for Manim scenes despite having a virtual environment set up.

---

## Root Cause Analysis

### 1. Wrong Manim Version Installed
- **Installed:** Manim Community Edition v0.22.1 (stable release from PyPI)
- **Required:** Manim v0.30.0a1 (prerelease/development version)

> **Key Finding:** According to the [Manim Cue documentation](https://github.com/behackl/manim-cue), the extension **requires the development version of Manim (0.30.0a1)** until the next stable release. The stable v0.22.1 lacks the features that Manim Cue needs.

### 2. Incorrect VS Code Configuration
The `.vscode/settings.json` had an empty `manimCue.pythonPath`:
```json
{
    "manimCue.pythonPath": ""
}
```
This setting must point to the Python executable in the virtual environment.

### 3. Missing "Set Up Python Environment" Step
The Manim Cue extension provides a command **`Manim Cue: Set Up Python Environment`** that automatically:
- Creates a `.venv` folder in the workspace
- Installs Manim 0.30.0a1 from PyPI
- Configures the Python interpreter for the extension

This command was never run.

---

## Solution Steps

### Step 1: Fix VS Code Settings
Update `.vscode/settings.json` to point to the virtual environment's Python:

```json
{
    "manimCue.pythonPath": "${workspaceFolder}/.venv/Scripts/python.exe"
}
```

> **Note:** Use `${workspaceFolder}` variable for portability across machines. On Windows, the path is `.venv/Scripts/python.exe`; on macOS/Linux it would be `.venv/bin/python`.

### Step 2: Install Required Manim Version (0.30.0a1)

**Option A: Using the Manim Cue Command (Recommended)**
1. Open Command Palette (`Ctrl+Shift+P`)
2. Run **`Manim Cue: Set Up Python Environment`**
3. Choose **"Create with the selected Python"**
4. Wait for completion, then run **`Manim Cue: Check Python Environment`** → Should show **"Ready"**

**Option B: Manual Installation (What we did)**
```powershell
# Activate virtual environment and install prerelease
D:\1_ProjDir\03_Manim\.venv\Scripts\python.exe -m pip install "manim==0.30.0a1"
```

### Step 3: Verify Installation
```powershell
# Check manim version
D:\1_ProjDir\03_Manim\.venv\Scripts\manim --version
# Output: Manim Community v0.30.0a1

# Test render a scene
D:\1_ProjDir\03_Manim\.venv\Scripts\manim render D:\1_ProjDir\03_Manim\01_LearnManim\notebooks\ManimCueTest.py Example1 -pql
```

### Step 4: Use Manim Cue in VS Code
1. Open a Python file with a `Scene` class (e.g., `ManimCueTest.py`)
2. Click **▶ Open Manim Cue** above the class, or run **`Manim Cue: Open Scene`** from Command Palette
3. The preview panel should show frames, timeline, and video

---

## Verification Checklist

| Check                   | Command/Action                        | Expected Result                                                        |
| ----------------------- | ------------------------------------- | ---------------------------------------------------------------------- |
| Python path in settings | `.vscode/settings.json`               | `"manimCue.pythonPath": "${workspaceFolder}/.venv/Scripts/python.exe"` |
| Manim version           | `manim --version`                     | `Manim Community v0.30.0a1`                                            |
| Environment check       | `Manim Cue: Check Python Environment` | **Ready**                                                              |
| Scene renders           | `manim render file.py SceneName -pql` | Video plays successfully                                               |
| Cue preview opens       | Click ▶ Open Manim Cue                | Preview panel shows timeline & frames                                  |

---

## Common Issues & Fixes

### Issue: "Manim is not installed in this Python environment"
**Fix:** Run `Manim Cue: Set Up Python Environment` or manually install with `pip install "manim==0.30.0a1"`

### Issue: "This Manim version does not have the features Cue needs"
**Fix:** You have stable Manim (e.g., v0.22.1). Upgrade to prerelease: `pip install "manim==0.30.0a1"`

### Issue: Preview stays "OUTDATED"
**Fix:** 
1. Save the scene file (`Ctrl+S`)
2. Press **↻ Refresh** in the timeline
3. Check **Manim Cue: Show Log** for errors

### Issue: Import errors / missing assets
**Fix:** Ensure the working directory is correct. Set **`Manim Cue: Working Directory`** in VS Code settings if needed.

### Issue: System dependencies missing (Cairo, Pango, FFmpeg)
**Fix:** Install system packages:
- **Windows:** Download from [GTK](https://github.com/tschoonj/GTK-for-Windows-Runtime-Environment-Installer) or use conda: `conda install -c conda-forge cairo pango ffmpeg`
- **macOS:** `brew install cairo pango ffmpeg`
- **Linux:** `sudo apt install libcairo2-dev libpango1.0-dev ffmpeg`

---

## Project-Specific Configuration

### Current Working Setup (as of 2026-12-08)

| Component | Version/Path |
|-----------|--------------|
| Python | 3.12.10 |
| Virtual Env | `D:\1_ProjDir\03_Manim\.venv` |
| Manim | 0.30.0a1 (prerelease) |
| VS Code Setting | `"manimCue.pythonPath": "${workspaceFolder}/.venv/Scripts/python.exe"` |
| Test File | `01_LearnManim/notebooks/ManimCueTest.py` |

### File Structure
```
D:\1_ProjDir\03_Manim\
├── .venv/                    # Virtual environment (Python 3.12.10)
│   └── Scripts/
│       ├── python.exe
│       └── manim.exe
├── .vscode/
│   └── settings.json         # Fixed: points to .venv Python
├── 01_LearnManim/
│   └── notebooks/
│       └── ManimCueTest.py   # Test scene
└── TroubleShooting.md        # This file
```

---

## Useful Commands Reference

```powershell
# Activate virtual environment
D:\1_ProjDir\03_Manim\.venv\Scripts\Activate.ps1

# Install/update Manim prerelease
python -m pip install "manim==0.30.0a1"

# Check Manim version
manim --version

# Render scene (low quality, preview)
manim render path/to/file.py SceneName -pql

# Render scene (high quality)
manim render path/to/file.py SceneName -pqh

# Check health
manim checkhealth
```

---

## VS Code Commands for Manim Cue

| Command | Description |
|---------|-------------|
| `Manim Cue: Open Scene` | Opens preview for current scene |
| `Manim Cue: Check Python Environment` | Verifies environment readiness |
| `Manim Cue: Set Up Python Environment` | Creates .venv & installs Manim 0.30.0a1 |
| `Manim Cue: Select Python` | Manually select Python interpreter |
| `Manim Cue: Show Log` | Shows detailed logs for debugging |
| `Manim Cue: Clear Caches` | Clears rendered frame/video caches |

---

## References

- [Manim Cue GitHub Repository](https://github.com/behackl/manim-cue)
- [Manim Cue Marketplace](https://marketplace.visualstudio.com/items?itemName=behackl.manim-cue)
- [Manim Cue Troubleshooting Docs](https://github.com/behackl/manim-cue/blob/main/docs/troubleshooting.md)
- [Manim Community Installation Guide](https://docs.manim.community/en/stable/installation.html)
- [Manim Cue Usage Documentation](https://github.com/behackl/manim-cue/blob/main/docs/usage.md)

---

## Notes for Future Maintenance

1. **Manim 0.30.0a1 is a prerelease** - When stable v0.30.0 is released, update to the stable version:
   ```bash
   pip install -U manim
   ```

2. **Keep .vscode/settings.json in version control** - The `${workspaceFolder}` variable makes it portable.

3. **If switching Python versions** - Re-run `Manim Cue: Set Up Python Environment` or update the `manimCue.pythonPath` setting.

4. **For team collaboration** - Document the required Manim version in a `requirements.txt` or `pyproject.toml`:
   ```toml
   [project]
   dependencies = [
       "manim==0.30.0a1",
   ]
   ```

---

*Document created: 2026-12-08*  
*Last updated: 2026-12-08*  
*Status: ✅ Resolved - Manim Cue now works with Manim 0.30.0a1*