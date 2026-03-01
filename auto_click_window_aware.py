import pyautogui
import pygetwindow as gw
import time
import random

# Set this to the exact title of your Antigravity window.
WINDOW_TITLE = "Google Antigravity"

# Offset from the window's top-left corner to land in the title bar (safe area)
TITLE_BAR_OFFSET_X = 10
TITLE_BAR_OFFSET_Y = 10

print("Starting window-aware AFK script in 5 seconds...")
print("To stop this script at any time, slam your mouse cursor into any of the 4 corners of your monitor.")
time.sleep(5)

try:
    while True:
        # 1. Find the Antigravity window by its title
        windows = gw.getWindowsWithTitle(WINDOW_TITLE)
        if not windows:
            print(f"Could not find a window with title '{WINDOW_TITLE}'. Retrying in 10 seconds...")
            time.sleep(10)
            continue

        window = windows[0]

        # 2. Calculate a safe click position (top-left area of the window title bar)
        safe_x = window.left + TITLE_BAR_OFFSET_X
        safe_y = window.top + TITLE_BAR_OFFSET_Y

        # 3. Click the safe spot to ensure the window has focus
        pyautogui.click(x=safe_x, y=safe_y)
        print(f"Clicked at ({safe_x}, {safe_y}) to gain focus.")

        # A tiny pause to ensure the OS registers the window focus
        time.sleep(0.5)

        # 4. Send the Ctrl + Enter keystroke
        pyautogui.hotkey('ctrl', 'enter')
        print("Sent Ctrl + Enter.")

        # 5. Calculate the randomized delay: between 30 and 90 seconds
        delay = random.randint(30, 90)
        print(f"Sleeping for {delay} seconds...\n")

        # 6. Wait for the next cycle
        time.sleep(delay)

except pyautogui.FailSafeException:
    # PyAutoGUI has a built-in fail-safe. Moving the mouse to a screen corner aborts the script.
    print("\nFail-safe triggered! Mouse moved to the corner. Script stopped.")
except KeyboardInterrupt:
    print("\nScript manually stopped via terminal.")
