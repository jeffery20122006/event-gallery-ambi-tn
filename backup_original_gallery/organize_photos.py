import os
import shutil

zip_dir = 'assets/temp_zip'
dest_dir = 'assets/molecular-oncology-2026'

os.makedirs(dest_dir, exist_ok=True)

# List of all files in zip_dir sorted
files = sorted([f for f in os.listdir(zip_dir) if f.endswith(('.jpeg', '.jpg', '.png'))])

# Let's keep our 5 named highlight photos as the first 5, or rename all in a clean sequence
# Let's inspect existing files
existing = [
    'hands-on-lab-training.jpg',
    'inauguration-lamp-lighting.jpg',
    'molecular-lab-faculty.jpg',
    'organizing-committee.jpg',
    'valedictory-delegates-group.jpg'
]

# Copy the 26 images from zip
count = 0
for idx, f in enumerate(files):
    src = os.path.join(zip_dir, f)
    # clean name
    ext = os.path.splitext(f)[1].lower()
    new_name = f"workshop-gallery-{idx+1:02d}{ext}"
    dest = os.path.join(dest_dir, new_name)
    shutil.copy2(src, dest)
    count += 1

print(f"Copied {count} photos from zip to {dest_dir}")
all_dest_files = sorted(os.listdir(dest_dir))
print(f"Total photos in {dest_dir}: {len(all_dest_files)}")
for f in all_dest_files:
    print(" -", f)
