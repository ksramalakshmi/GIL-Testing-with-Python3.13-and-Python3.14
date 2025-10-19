from PIL import Image, ImageOps
import threading
import time
import glob

def augment_image(path):
    img = Image.open(path)
    flipped = ImageOps.mirror(img)
    rotated = img.rotate(45)
    return flipped, rotated

image_paths = glob.glob('images/*.png')[:8]  # Sample 8 images
start = time.time()
threads = []

for path in image_paths:
    t = threading.Thread(target=augment_image, args=(path,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

print(f"Data augmentation time: {time.time() - start:.2f}s")
