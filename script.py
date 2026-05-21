import os
import re
import time
import datetime
import piexif

def find_whatsapp_folders():
    """Scans common Android paths for WhatsApp Media folders."""
    possible_bases = [
        "/storage/emulated/0/Android/media/com.whatsapp/WhatsApp/Media",
        "/storage/emulated/0/WhatsApp/Media", # For older Android versions
        "/storage/emulated/0/Android/media/com.whatsapp/WhatsApp/accounts/1001/Media", # Dual messenger
        "/storage/emulated/0/Android/media/com.whatsapp/WhatsApp/accounts/1002/Media"
    ]
    
    target_folders = []
    for base in possible_bases:
        if os.path.exists(base):
            img_path = os.path.join(base, "WhatsApp Images")
            vid_path = os.path.join(base, "WhatsApp Video")
            
            # If the folder exists, add it to our menu options
            if os.path.exists(img_path): target_folders.append(img_path)
            if os.path.exists(vid_path): target_folders.append(vid_path)
            
    return target_folders

def process_folder(base_folder):
    """Processes the chosen folder, including its Private and Sent subdirectories."""
    print(f"\nScanning: {base_folder}")
    print("This will include Private and Sent subfolders...\n")
    
    pattern = re.compile(r'(IMG|VID)-(\d{4})(\d{2})(\d{2})-WA(\d{4})\.(jpe?g|mp4)$', re.IGNORECASE)
    count = 0
    
    # os.walk automatically goes through the main folder AND all subfolders
    for root, dirs, files in os.walk(base_folder):
        for filename in files:
            match = pattern.match(filename)
            if not match:
                continue
                
            # root is the current folder (could be main, Private, or Sent)
            filepath = os.path.join(root, filename)
            prefix, year, month, day, sequence, ext = match.groups()
            
            try:
                # Reconstruct time
                base_time = datetime.datetime(int(year), int(month), int(day), 12, 0, 0)
                time_delta = datetime.timedelta(seconds=int(sequence))
                new_datetime = base_time + time_delta
            except ValueError:
                continue

            timestamp = time.mktime(new_datetime.timetuple())
            exif_time_str = new_datetime.strftime("%Y:%m:%d %H:%M:%S")

            # 1. Update EXIF if it is an Image
            if ext.lower() in ['jpg', 'jpeg']:
                try:
                    exif_dict = piexif.load(filepath) if b"exif" in piexif.load(filepath) else {"0th": {}, "Exif": {}}
                    exif_dict["Exif"][piexif.ExifIFD.DateTimeOriginal] = exif_time_str.encode('utf-8')
                    exif_dict["Exif"][piexif.ExifIFD.DateTimeDigitized] = exif_time_str.encode('utf-8')
                    
                    exif_bytes = piexif.dump(exif_dict)
                    piexif.insert(exif_bytes, filepath)
                except Exception:
                    pass

            # 2. Update OS Modification Time (Both Images & Videos)
            try:
                os.utime(filepath, (timestamp, timestamp))
                
                # Print just the subfolder and filename for cleaner output
                short_path = os.path.relpath(filepath, base_folder)
                print(f"Fixed: {short_path} -> {new_datetime.strftime('%Y-%m-%d %H:%M:%S')}")
                count += 1
            except Exception as e:
                print(f"Failed on {filename}: {e}")
                
    print(f"\n--- DONE ---")
    print(f"Successfully fixed {count} files in this directory tree.")

def main():
    print("=== WhatsApp Media Date Fixer ===")
    folders = find_whatsapp_folders()
    
    if not folders:
        print("\nERROR: No WhatsApp folders found.")
        print("Please ensure Pydroid 3 has 'Allow management of all files' permission in Android Settings.")
        return
        
    print("\nFound the following WhatsApp media folders:")
    for i, folder in enumerate(folders):
        print(f"[{i + 1}] {folder}")
        
    print(f"[{len(folders) + 1}] Process ALL of the above folders at once")
    print(f"[0] Exit")
    
    try:
        choice = int(input("\nEnter the number of your choice and press Enter: "))
    except ValueError:
        print("Invalid input. Exiting.")
        return
        
    if choice == 0:
        print("Exiting...")
        return
    elif 1 <= choice <= len(folders):
        process_folder(folders[choice - 1])
    elif choice == len(folders) + 1:
        for folder in folders:
            process_folder(folder)
    else:
        print("Invalid choice. Exiting.")

if __name__ == "__main__":
    main()
