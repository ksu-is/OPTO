from ast import If
import os
import hashlib
def scan_photos(folder):
    photos = []
    for file in os.listdir(folder):
        if file.lower().endswith((".jpg", ".jpeg", ".png", ".heic")):
            photos.append(file)
    return photos
def hash_photo(path):
    with open(path, "rb") as photo:
        return hashlib.sha256(photo.read()).hexdigest()
folder = input("Enter your photo folder: ")
if not os.path.isdir(folder):
    print("Folder not found.")
    exit()
photos = scan_photos(folder)
hashes = {}
total_storage = 0
for file in photos:
    path = os.path.join(folder, file)
    size = os.path.getsize(path)
    total_storage += size
    size_mb = size / (1024 * 1024)
    print(f"{file}: {size_mb:.2f} MB")
    photo_hash = hash_photo(path)
    if photo_hash in hashes:
        hashes[photo_hash].append(file)
    else:
        hashes[photo_hash] = [file]
print("\nDuplicate Photo Recommendations:")
for phot_hash, files in hashes.items():
    if len(files) > 1:
        print("\nDuplicate group:")
        for i in range(len(files)):
            print(i + 1, files[i])
        choice = input("Enter the number of the photo you want to keep: ")
        if choice.isdigit() and 1 <= int(choice) <= len(files):
            keep = files[int(choice) - 1]
            print("Selected to keep:", keep)
            for file in files:
                if file != keep:
                        print("Recommended to delete:", file)
        else:
          print("Invalid selection.")
duplicate_count = 0
saved_space = 0
for files in hashes.values():
    if len(files) > 1:
        extra_copies = len(files) - 1
        duplicate_count += extra_copies
        path = os.path.join(folder, files[0])
        size = os.path.getsize(path)
        saved_space += size * extra_copies
print("\n==============================")
print("     OPTO STORAGE SUMMARY")
print("==============================")
print(f"Total photos scanned: {len(photos)}")
print(f"Extra duplicate copies: {duplicate_count}")
print(f"Current storage: {total_storage / (1024 * 1024):.2f} MB")
print(f"Potential savings: {saved_space / (1024 * 1024):.2f} MB")

remaining_storage = total_storage - saved_space

print(f"Storage after cleanup: {remaining_storage / (1024 * 1024):.2f} MB")
print("==============================")
print("No photos have been deleted.")
