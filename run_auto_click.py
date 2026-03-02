"""
Run this script to set your click coordinates, then start the auto-click loop.

- Click anywhere within 5 seconds to lock in that position as the safe spot.
- Or do nothing: after 5 seconds the current mouse position is used.

Coordinates are then passed to auto_click.py and the AFK loop starts.
"""

import sys
import threading
import subprocess
import os

# Capture coordinates: from click (x, y) or None until set
captured = {"x": None, "y": None, "ready": threading.Event()}


def on_click(x, y, button, pressed):
    if not pressed:
        return
    captured["x"], captured["y"] = x, y
    captured["ready"].set()


def main():
    from pynput import mouse
    import pyautogui

    print("Set your safe-spot coordinates:")
    print("  - CLICK somewhere within 5 seconds to use that position,")
    print("  - or leave the mouse where you want and wait 5 seconds.")
    print()

    listener = mouse.Listener(on_click=on_click)
    listener.start()

    # Wait up to 5 seconds for a click
    captured["ready"].wait(timeout=5.0)
    listener.stop()

    if captured["x"] is not None and captured["y"] is not None:
        x, y = captured["x"], captured["y"]
        print(f"Coordinates locked from click: ({x}, {y})")
    else:
        x, y = pyautogui.position()
        print(f"Coordinates locked from current position (5s elapsed): ({x}, {y})")

    print("Starting auto_click.py with these coordinates...\n")
    script_dir = os.path.dirname(os.path.abspath(__file__))
    auto_click_path = os.path.join(script_dir, "auto_click.py")
    subprocess.run([sys.executable, auto_click_path, str(x), str(y)], cwd=script_dir)


if __name__ == "__main__":
    main()
