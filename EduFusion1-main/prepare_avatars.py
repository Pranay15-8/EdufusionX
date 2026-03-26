import os
from PIL import Image

def make_square_padded(img):
    w, h = img.size
    side = max(w, h)
    # Create new square image with transparent background
    new_img = Image.new('RGBA', (side, side), (0, 0, 0, 0))
    # Paste exactly in the center
    paste_x = (side - w) // 2
    paste_y = (side - h) // 2
    new_img.paste(img, (paste_x, paste_y))
    return new_img

def main():
    base_dir = r"C:\Users\shivakrishna\Downloads\Edufusion-master\Edufusion-master"
    public_avatars_dir = os.path.join(base_dir, "public", "avatars")
    
    genders = ["male", "female"]
    versions = ["version1", "version2"]
    
    for gen in genders:
        for ver in versions:
            source_folder = os.path.join(base_dir, gen, ver)
            dest_folder = os.path.join(public_avatars_dir, gen, ver)
            
            os.makedirs(dest_folder, exist_ok=True)
            
            for level in range(1, 11):
                filename = f"{level}.png"
                source_path = os.path.join(source_folder, filename)
                dest_path = os.path.join(dest_folder, filename)
                
                if not os.path.exists(source_path):
                    print(f"Warning: {source_path} not found.")
                    continue
                
                # Open and process the image
                with Image.open(source_path) as img:
                    img = img.convert("RGBA")
                    # Pad to 1:1 aspect ratio, preserving resolution and visuals
                    square_img = make_square_padded(img)
                    square_img.save(dest_path, "PNG")
                    print(f"Saved: {dest_path}")
                
                # If level 10, also save as onboarding image
                if level == 10:
                    onboarding_filename = f"avatar_{gen}_v{ver.replace('version', '')}.png"
                    onboarding_path = os.path.join(public_avatars_dir, onboarding_filename)
                    square_img.save(onboarding_path, "PNG")
                    print(f"Saved onboarding image: {onboarding_path}")
                    
if __name__ == "__main__":
    main()
