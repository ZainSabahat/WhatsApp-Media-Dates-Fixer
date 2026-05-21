# WhatsApp Media Date Fixer

A Python script designed to restore the correct chronological order of your WhatsApp images and videos in your Android Gallery after transferring or restoring them to a new device.

## 📱 The Problem
When you receive media on WhatsApp, the app strips out all standard EXIF metadata (including the original `DateTimeOriginal` stamp) to save bandwidth and protect privacy. When you transfer these files to a new phone or a computer, the operating system assigns a new "Creation/Modification Date" equal to the exact moment the file was copied.

This completely ruins the sorting order in gallery apps like Google Photos or Samsung Gallery, displaying years-old photos as if they were taken today.

## 🛠️ The Solution
Fortunately, WhatsApp uses a strict naming convention: `IMG-YYYYMMDD-WAXXXX.jpg` or `VID-YYYYMMDD-WAXXXX.mp4`.

This script scans your WhatsApp media folders, extracts the exact date from the filenames, and automatically injects it back into:
* **The EXIF Metadata** (for Images)
* **The OS Modification Time** (for both Images and Videos)

## ✨ Features
* **Fully Automated:** Recursively scans your main WhatsApp folders, including Private and Sent subfolders.
* **Dual Messenger Support:** Automatically detects default WhatsApp paths as well as Dual Messenger (`accounts/1001/`) paths.
* **Runs Natively on Android:** Designed to be run directly on your phone without needing a PC or a rooted device.
* **Maintains Order:** Adds the sequence number (the `WAXXXX` part) as seconds to ensure multiple pictures from the same day remain in perfect chronological order.

## 🚀 How to Use (Directly on Android)
You can run this script directly on your phone using a free Python IDE app.

### Step 1: Prepare the Environment
1. Download **Pydroid 3 - IDE for Python 3** from the Google Play Store.
2. Go to your phone's **Settings > Apps > Pydroid 3 > Permissions** and grant **Allow management of all files** (or "Storage"). This is required so the script can edit the media files.
3. Open Pydroid 3, open the side menu (three lines top left), tap **Pip**, search for `piexif`, and tap **Install**.

### Step 2: Run the Script
1. Open Pydroid 3 and create a new file.
2. Copy and paste the entire code from `whatsapp_fixer.py` into the editor.
3. Tap the big **Yellow Play Button** in the bottom right corner.
4. An interactive menu will appear in the terminal, listing the WhatsApp media folders it found on your device.
5. Type the number corresponding to the folder you want to fix (or select the option to fix all of them) and press **Enter**.

## ⚠️ Troubleshooting: My Gallery Still Shows the Old Dates!
If the script successfully finishes but your Samsung/Android Gallery is still showing the incorrect dates, this is due to Android's Media Store caching. The gallery is reading an old database instead of looking at the freshly updated files.

**Method1: The Classic Restart**

Simply restart your phone. When Android boots up, it automatically runs a media scan in the background to check for new or modified files. Give it a minute or two after turning it back on, and your gallery should finally reflect the correct chronological order.

**Method 2: The "Folder Shuffle" Fix:**

1. Open your phone's built-in File Manager (e.g., Samsung "My Files").
2. Navigate to the folder you just processed (e.g., `Internal Storage > Android > media > com.whatsapp > WhatsApp > Media > WhatsApp Video`).
3. Select all the files inside.
4. **Move** them to a temporary new folder outside the WhatsApp directory (e.g., directly on your main Internal Storage).
5. Once moved, select them all again and **Move** them exactly back into the original WhatsApp folder.

*By physically moving the files out and back in using the official file manager, Android is forced to rescan them and immediately update the Media Store database with the new dates.*

## 📜 Disclaimer
> **Always ensure you have a backup** of your important media before running any script that modifies files or metadata. Use at your own risk.
