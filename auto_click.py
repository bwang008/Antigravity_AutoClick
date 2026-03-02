import pyautogui
import time
import random
import sys

# --- Sound detection (Antigravity completion sound) ---
SOUND_TIMEOUT_SEC = 120       # max wait for completion sound before next click anyway
SOUND_THRESHOLD = 0.008       # RMS above this = sound playing (tune if needed)
SILENCE_DURATION_SEC = 0.5    # silence this long after sound = "job done"
SAMPLE_RATE = 48000
CHUNK_FRAMES = 1024


def _get_loopback_mic():
    """Return a loopback microphone if available (for capturing system audio)."""
    try:
        import soundcard as sc
        mics = sc.all_microphones(include_loopback=True)
        for m in mics:
            name = (getattr(m, "name", None) or str(m)).lower()
            if getattr(m, "isloopback", False):
                return m
            if "loopback" in name or "stereo mix" in name or "wave out" in name or "what u hear" in name:
                return m
        if mics:
            return mics[-1]
    except Exception:
        pass
    return None


def wait_for_completion_sound():
    """
    Wait until we hear sound then silence (Antigravity's "job done" sound), or timeout.
    Returns True if completion sound was detected, False if we timed out.
    """
    mic = _get_loopback_mic()
    if mic is None:
        return False
    try:
        import numpy as np
    except ImportError:
        return False
    try:
        with mic.recorder(samplerate=SAMPLE_RATE, blocksize=CHUNK_FRAMES) as rec:
            t0 = time.monotonic()
            heard_sound = False
            silence_since = None
            while (time.monotonic() - t0) < SOUND_TIMEOUT_SEC:
                chunk = rec.record(numframes=CHUNK_FRAMES)
                if chunk is None or chunk.size == 0:
                    time.sleep(0.01)
                    continue
                arr = np.asarray(chunk, dtype=np.float64)
                if arr.dtype == np.int16 or arr.max() > 1 or arr.min() < -1:
                    arr = arr / 32768.0
                rms = float(np.sqrt(np.mean(arr ** 2)))
                if rms > SOUND_THRESHOLD:
                    heard_sound = True
                    silence_since = None
                elif heard_sound:
                    if silence_since is None:
                        silence_since = time.monotonic()
                    elif (time.monotonic() - silence_since) >= SILENCE_DURATION_SEC:
                        return True
                time.sleep(0)
            return False
    except Exception:
        return False


# Coordinates of a "safe" spot (e.g. title bar or blank margin). Set via CLI or defaults.
if len(sys.argv) >= 3:
    try:
        SAFE_X = int(sys.argv[1])
        SAFE_Y = int(sys.argv[2])
    except ValueError:
        SAFE_X, SAFE_Y = 500, 200
else:
    SAFE_X, SAFE_Y = 500, 200

print(f"Using coordinates: ({SAFE_X}, {SAFE_Y})")
if _get_loopback_mic() is not None:
    print("Sound detection: enabled (will trigger next click when Antigravity completion sound plays).")
else:
    print("Sound detection: no loopback device found — using 15–45 s random delay instead.")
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

        # 2. Send Alt + Enter to start the job
        pyautogui.hotkey('alt', 'enter')
        print("Sent Alt + Enter.")

        # 3. Wait for Antigravity's completion sound, or fall back to random delay
        detected = wait_for_completion_sound()
        if detected:
            print("Completion sound detected — starting next cycle.\n")
        else:
            delay = random.randint(15, 45)
            print(f"No sound detected (or loopback unavailable). Sleeping {delay} s...\n")
            time.sleep(delay)

except pyautogui.FailSafeException:
    # PyAutoGUI has a built-in fail-safe. Moving the mouse to a screen corner aborts the script.
    print("\nFail-safe triggered! Mouse moved to the corner. Script stopped.")
except KeyboardInterrupt:
    print("\nScript manually stopped via terminal.")
