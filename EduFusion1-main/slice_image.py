import sys
import os
from PIL import Image

def slice_image(image_path):
    print(f"Opening {image_path}...")
    try:
        img = Image.open(image_path)
    except Exception as e:
        print(f"Error opening image: {e}")
        return

    W, H = img.size
    qw, qh = W // 2, H // 2

    # Step 1: Define the 4 main sections
    # - Top-left → Male Version A
    # - Top-right → Male Version B
    # - Bottom-left → Female Version A
    # - Bottom-right → Female Version B
    quadrants = {
        "male/version1": (0, 0, qw, qh),
        "male/version2": (qw, 0, W, qh),
        "female/version1": (0, qh, qw, H),
        "female/version2": (qw, qh, W, H)
    }
    
    # After analyzing the actual visual panels, there are exactly 8 character slots.
    # The labels match [1, 2, 3, 4, 5, 6, 7, 10]. We divide by 8 to hit the grid perfectly.
    NUM_SLICES = 8
    level_names = ["1.png", "2.png", "3.png", "4.png", "5.png", "6.png", "7.png", "10.png"]
    
    for folder, (left, top, right, bottom) in quadrants.items():
        # strictly preserving original resolution, no filters/blur
        os.makedirs(folder, exist_ok=True)
        print(f"Slicing quadrant into {folder}/ ...")
        
        # Crop the raw quadrant exactly
        quad_img = img.crop((left, top, right, bottom))
        
        slice_width = qw // NUM_SLICES
        
        for i in range(NUM_SLICES):
            # Calculate exact bounds for each vertical slice
            s_left = i * slice_width
            s_top = 0
            s_right = (i + 1) * slice_width
            s_bottom = qh
            
            # Snap the final slice exactly to the right-most edge to prevent pixel discarding
            if i == NUM_SLICES - 1:
                s_right = qw
                
            panel = quad_img.crop((s_left, s_top, s_right, s_bottom))
            
            save_path = os.path.join(folder, level_names[i])
            panel.save(save_path)
            
    print("Done! All 4 sections have been properly split into 8 precise slices (1.png to 10.png, skipping 8&9 matching labels).")
    print("Zero enhancements, blurring, or resizing were applied (Proportions kept intact).")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python slice_image.py <path_to_image>")
        sys.exit(1)
    
    slice_image(sys.argv[1])
