import pyautogui
import time
import random

# Set these to the coordinates of a "safe" spot on the Antigravity window
# (e.g., the very top title bar, or a blank margin) to avoid clicking links.
SAFE_X = 500
SAFE_Y = 200

print("Starting AFK script in 5 seconds...")
print("To stop this script at any time, slam your mouse cursor into any of the 4 corners of your monitor.")
time.sleep(5)

try:
    while True:
        # 1. Click the safe spot to ensure the window has focus
        pyautogui.click(x=SAFE_X, y=SAFE_Y)
        print(f"Clicked at ({SAFE_X}, {SAFE_Y}) to gain focus.")

        # A tiny pause to ensure the OS registers the window focus
        time.sleep(0.5)

        # 2. Send the Ctrl + Enter keystroke
        pyautogui.hotkey('ctrl', 'enter')
        print("Sent Ctrl + Enter.")

        # 3. Calculate the randomized delay: between 30 and 90 seconds
        delay = random.randint(30, 90)
        print(f"Sleeping for {delay} seconds...\n")

        # 4. Wait for the next cycle
        time.sleep(delay)

except pyautogui.FailSafeException:
    # PyAutoGUI has a built-in fail-safe. Moving the mouse to a screen corner aborts the script.
    print("\nFail-safe triggered! Mouse moved to the corner. Script stopped.")
except KeyboardInterrupt:
    print("\nScript manually stopped via terminal.")
