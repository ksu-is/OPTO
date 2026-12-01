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
photos = scan_photos("test_images")
for file in photos:
    path = os.path.join("test_images", file)
    size = os.path.getsize(path)
    size_mb = size / (1024 * 1024)
    print(f"{file}: {size_mb:.2f} MB")
    print(f"Hash: {hash_photo(path)}")