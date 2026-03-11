# Touchless Workspace Controller Instructions

## How to Start the App

1. Open a terminal (like PowerShell).
2. Navigate to your project folder:
   ```powershell
   cd C:\Users\ASUS\.gemini\antigravity\scratch\touchless_controller
   ```
3. Run the script using the virtual environment's Python path:
   ```powershell
   .\venv\Scripts\python.exe main.py
   ```
4. A window named **Touchless Workspace Controller** will open, showing your webcam feed. As soon as this window appears, the camera tracking and gestures are active.

---

## How to Stop the App

There are two ways to stop the controller:

### Method 1 (The Normal Way)
1. **Click on the video feed window** (the one showing your face/hands) to make sure it's the active window.
2. Press the **`q`** key on your keyboard.
3. The window will close and the camera will turn off.

### Method 2 (The Force Quit Way)
If the window freezes or you can't click it:
1. Go back to the terminal (PowerShell) where you typed the command to start the app.
2. Click inside the terminal window to make it active.
3. Press **`Ctrl + C`** on your keyboard to force the script to stop.
