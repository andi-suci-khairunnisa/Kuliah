import os
import shutil
import urllib.request
import zipfile
import random

# 1. Buat struktur direktori
target_dir = os.path.join("data", "benchmark", "images")
os.makedirs(target_dir, exist_ok=True)

# 2. Salin gambar bawaan YOLOv5 jika ada
default_images = ["bus.jpg", "zidane.jpg"]
for img in default_images:
    src = os.path.join("data", "images", img)
    if os.path.exists(src):
        shutil.copy(src, os.path.join(target_dir, img))

# 3. Unduh subset gambar dari repository Ultralytics / COCO128
url = "https://ultralytics.com/assets/coco128.zip"
zip_path = "coco128.zip"

print("Mengunduh dataset COCO128...")
urllib.request.urlretrieve(url, zip_path)

with zipfile.ZipFile(zip_path, 'r') as zip_ref:
    zip_ref.extractall("temp_coco")

# 4. Ambil 62 gambar acak agar total menjadi tepat 64 gambar (kelipatan 16)
coco_img_dir = os.path.join("temp_coco", "coco128", "images", "train2017")
all_imgs = [f for f in os.listdir(coco_img_dir) if f.endswith(('.jpg', '.png'))]

random.seed(42)  # Seed tetap agar pemilihan gambar konsisten & reproducible
selected_imgs = random.sample(all_imgs, 62)

for img in selected_imgs:
    shutil.copy(os.path.join(coco_img_dir, img), os.path.join(target_dir, img))

# 5. Bersihkan file sementara
os.remove(zip_path)
shutil.rmtree("temp_coco")

total = len(os.listdir(target_dir))
print(f"Selesai! Total {total} gambar siap digunakan di '{target_dir}'.")