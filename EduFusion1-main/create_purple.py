from PIL import Image, ImageEnhance, ImageOps
import os

def create_purple_tint(img, intensity=0.5):
    # Convert to RGBA
    img = img.convert("RGBA")
    
    # Create a solid purple image of the same size
    purple = Image.new('RGBA', img.size, (138, 43, 226, 255)) # Blueviolet
    
    # Blend them together
    tinted = Image.blend(img, purple, intensity)
    
    # Preserve original alpha channel
    r, g, b, a = img.split()
    tinted_r, tinted_g, tinted_b, _ = tinted.split()
    
    final = Image.merge("RGBA", (tinted_r, tinted_g, tinted_b, a))
    return final

def add_glow(img, glow_color=(200, 50, 255), amount=1.2):
    # Simple brightness and contrast bump to simulate glowing power
    enhancer = ImageEnhance.Contrast(img)
    img = enhancer.enhance(amount)
    enhancer = ImageEnhance.Color(img)
    img = enhancer.enhance(amount)
    return img

def main():
    base_dir = r"c:\Users\shivakrishna\Downloads\Edufusion-master\Edufusion-master\public\avatars\female\version2"
    source_img_path = os.path.join(base_dir, "8.png")
    
    if not os.path.exists(source_img_path):
        print(f"Source image not found: {source_img_path}")
        return
        
    print(f"Loading base image from {source_img_path}")
    
    with Image.open(source_img_path) as img:
        # Create stage 9 - Medium purple tint and slight power glow
        stage9 = create_purple_tint(img, intensity=0.3)
        stage9 = add_glow(stage9, amount=1.2)
        stage9_path = os.path.join(base_dir, "9.png")
        stage9.save(stage9_path, "PNG")
        print(f"Created Stage 9: {stage9_path}")
        
        # Create stage 10 - Strong purple tint and high power glow
        stage10 = create_purple_tint(img, intensity=0.55)
        stage10 = add_glow(stage10, amount=1.5)
        stage10_path = os.path.join(base_dir, "10.png")
        stage10.save(stage10_path, "PNG")
        print(f"Created Stage 10: {stage10_path}")
        
        # Also copy stage 10 to the selection avatar
        selection_path = r"c:\Users\shivakrishna\Downloads\Edufusion-master\Edufusion-master\public\avatars\avatar_female_v2.png"
        stage10.save(selection_path, "PNG")
        print(f"Updated Selection Avatar: {selection_path}")

if __name__ == "__main__":
    main()
