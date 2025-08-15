import subprocess
import time
import keyboard

# === CONFIG ===
BUSID = "1-4"           # <-- Change to your camera's BUSID from `usbipd list`
DISTRO = "Ubuntu"       # <-- Change to your actual WSL distro from `wsl -l`

def attach_usb():
    print(f"Attaching USB device {BUSID} to WSL ({DISTRO})...")
    try:
        result = subprocess.run(
            ["powershell.exe", "usbipd", "attach", "--busid", BUSID, "--distribution", DISTRO],
            capture_output=True, text=True
        )
        print(result.stdout.strip())
        if "Successfully attached" not in result.stdout:
            print("USB attach might have failed or already attached.")
    except Exception as e:
        print("Failed to attach USB device:", e)

def take_photo():
    print("Taking photo...")
    result = subprocess.run(["gphoto2", "--capture-image", "--keep"],
                            capture_output=True, text=True)
    if result.returncode == 0:
        print("Photo taken and saved to SD card.")
    else:
        print("Error taking photo:", result.stderr)

def main():
    attach_usb()
    print("\n🚀 Photo booth ready. Press SPACEBAR to take a photo.\n")
    try:
        while True:
            if keyboard.is_pressed("space"):
                print("Trigger received!")
                take_photo()

            time.sleep(0.1)
    except KeyboardInterrupt:
        print("\nExiting photo booth.")

if __name__ == "__main__":
    main()
