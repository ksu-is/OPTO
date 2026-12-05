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
for file in photos:
    path = os.path.join(folder, file)
    size = os.path.getsize(path)
    size_mb = size / (1024 * 1024)
    print(f"{file}: {size_mb:.2f} MB")
    photo_hash = hash_photo(path)
    if photo_hash in hashes:
        hashes[photo_hash].append(file)
    else:
        hashes[photo_hash] = [file]
print("\nDuplicate Photo Recommendations:")
for photo_hash, files in hashes.items():
    if len(files) > 1:
        print("\nDuplicate group:")
        print("Recommended to keep:", files[0])
        for file in files[1:]:
            print("Recommended to delete:", file)
duplicate_count = 0
saved_space = 0
for files in hashes.values():
    if len(files) > 1:
        extra_copies = len(files) - 1
        duplicate_count += extra_copies
        path = os.path.join(folder, files[0])
        size = os.path.getsize(path)
        saved_space += size * extra_copies
print("\nStorage Summary:")
print(f"Total photos scanned: {len(photos)}")
print(f"Extra duplicate copies: {duplicate_count}")
print(f"Potential storage savings: {saved_space / (1024 * 1024):.2f} MB")