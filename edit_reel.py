import os
import numpy as np
try:
    from moviepy.editor import VideoFileClip, concatenate_videoclips, vfx
except ImportError:
    print("Installing moviepy... Please wait.")
    os.system("pip install moviepy numpy")
    from moviepy.editor import VideoFileClip, concatenate_videoclips, vfx

# Verbatim reference to your uploaded file
INPUT_VIDEO = "reel.mp4"
OUTPUT_VIDEO = "perfect_viral_art_reel.mp4"

def apply_high_contrast_bw(image):
    """
    Converts a frame to black & white and enhances contrast.
    This removes yellow tints and makes the graphite texture pop.
    """
    # Convert to grayscale using standard luminance weights
    gray = np.dot(image[...,:3], [0.2989, 0.5870, 0.1140])
    
    # Replicate channels back to RGB format
    bw_image = np.stack((gray,)*3, axis=-1).astype(np.uint8)
    
    # Apply contrast enhancement curve
    # Normalizes, stretches, and clamps values to create deep blacks and bright whites
    enhanced = bw_image.astype(float)
    enhanced = (enhanced - 128) * 1.35 + 128  # Boost contrast by 35%
    enhanced = np.clip(enhanced, 0, 255).astype(np.uint8)
    
    return enhanced

def create_perfect_reel():
    if not os.path.exists(INPUT_VIDEO):
        print(f"Error: Could not find the source video file '{INPUT_VIDEO}'.")
        print("Please make sure this script is in the same folder as your video file.")
        return

    print("Loading video file...")
    clip = VideoFileClip(INPUT_VIDEO)
    
    # Original video is roughly 16 seconds long. 
    # We will slice out the best high-action 2-second segments to make an 8-second high-energy edit.
    print("Slicing footage into high-retention cuts...")
    
    # Cut 1: The introduction / starting details (0s to 2s)
    cut1 = clip.subclip(0, 2)
    
    # Cut 2: Complex iris shading work (4s to 6s)
    cut2 = clip.subclip(4, 6)
    
    # Cut 3: The ultra-satisfying electric eraser highlights (10s to 12s)
    cut3 = clip.subclip(10, 12)
    
    # Cut 4: The final presentation/sweep reveal (13.5s to 15.5s)
    cut4 = clip.subclip(13.5, 15.5)
    
    print("Combining cuts...")
    edited_clip = concatenate_videoclips([cut1, cut2, cut3, cut4])
    
    # Apply the custom monochrome & high contrast filter
    print("Applying professional color grade (monochrome + contrast boost)...")
    polished_clip = edited_clip.fl_image(apply_high_contrast_bw)
    
    # Crop to focus closely on the eye drawing (cropping out background desktop clutter)
    # Target 9:16 aspect ratio centered on the drawing
    width, height = polished_clip.size
    target_width = int(height * (9/16))
    x_start = (width - target_width) // 2
    
    print("Cropping video to perfect 9:16 mobile ratio...")
    final_clip = polished_clip.crop(x1=x_start, y1=0, x2=x_start + target_width, y2=height)
    
    # Speed up the final clip slightly (by 15%) to make transitions snappier
    final_clip = final_clip.fx(vfx.speedx, 1.15)
    
    print(f"Rendering final viral reel to '{OUTPUT_VIDEO}'...")
    final_clip.write_videofile(
        OUTPUT_VIDEO,
        codec="libx264",
        audio_codec="aac",
        fps=30,
        preset="medium",
        threads=4
    )
    
    # Clean up resources
    clip.close()
    final_clip.close()
    print("\n🎉 Done! Your perfect viral art reel has been created successfully!")

if __name__ == "__main__":
    create_perfect_reel()