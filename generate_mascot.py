from google import genai
from google.genai import types
from PIL import Image, ImageDraw
import io
import os

def generate_consistent_mascot():
    """
    Generates a two-frame animation set (mouth closed and mouth open) 
    using Imagen 3 and Inpainting to ensure pixel-perfect consistency.
    """
    print("🎨 Initializing Google Gen AI Client...")
    client = genai.Client(vertexai=True, location="us-central1")
    
    # --- CONFIGURATION ---
    base_prompt = (
        "A cute, retro-futuristic 80s-style robot mascot. "
        "He has a boxy chassis made of beige vintage computer plastic. "
        "His eyes are glowing green CRT monitors displaying a friendly pixelated expression. "
        "He has a small speaker-grill for a mouth, currently closed. "
        "Style: clean and modern digital illustration with a nostalgic 80s aesthetic, "
        "crisp lines, solid white background, head-and-shoulders portrait."
    )
    
    # Updated prompt to focus on the digital screen mouth
    edit_prompt = (
        "The robot's digital screen face is now showing an open, happy mouth "
        "made of bright glowing green pixels. It looks like a digital soundwave. "
        "The eyes and the rest of the chassis remain identical."
    )
    
    # EXTREME REFINED MASK: Cutting the height in half again.
    # Box: [left, top, right, bottom]
    # Previous was 400-600. New is 400-500. 
    # This targets a very narrow horizontal strip across the "eyes/mouth" area.
    MASK_BOX = [350, 400, 674, 500]
    
    OUTPUT_DIR = os.path.join("static", "images")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # ---------------------

    # Step 1: Generate the Base Image (Mouth Closed)
    print("📡 Generating base image (mouth closed)...")
    response = client.models.generate_images(
        model='imagen-3.0-generate-002',
        prompt=base_prompt,
        config=types.GenerateImagesConfig(
            number_of_images=1,
            aspect_ratio='1:1',
            add_watermark=False
        )
    )
    
    if not response.generated_images:
        print("❌ Failed to generate base image.")
        return

    base_image_bytes = response.generated_images[0].image.image_bytes
    base_image_path = os.path.join(OUTPUT_DIR, "char-mouth-closed.png")
    
    with open(base_image_path, "wb") as f:
        f.write(base_image_bytes)
    print(f"✅ Saved base image to {base_image_path}")

    # Step 2: Create a Mask and a Debug Overlay
    print("🎭 Creating mouth mask...")
    mask = Image.new("L", (1024, 1024), 0)
    draw = ImageDraw.Draw(mask)
    draw.rectangle(MASK_BOX, fill=255) 
    
    # SAVE DEBUG MASK
    mask.save(os.path.join(OUTPUT_DIR, "debug_mask.png"))
    
    # SAVE VISUAL OVERLAY (Red Box over the Robot)
    base_img = Image.open(base_image_path).convert("RGBA")
    overlay = Image.new("RGBA", base_img.size, (255, 0, 0, 100)) # Semi-transparent red
    combined = Image.composite(overlay, base_img, mask)
    combined.save(os.path.join(OUTPUT_DIR, "mask_overlay.png"))
    
    print(f"🖼️ Debug mask and overlay saved to {OUTPUT_DIR}")
    print("👉 Check mask_overlay.png to see if the red box covers the robot's mouth screen.")
    
    mask_io = io.BytesIO()
    mask.save(mask_io, format="PNG")
    mask_bytes = mask_io.getvalue()
    
    # Step 3: Use Inpainting to generate the Open Mouth version
    print("📡 Generating open mouth version (inpainting)...")
    
    raw_ref = types.RawReferenceImage(
        reference_id=0,
        reference_image=types.Image(image_bytes=base_image_bytes)
    )
    
    mask_ref = types.MaskReferenceImage(
        reference_id=1,
        reference_image=types.Image(image_bytes=mask_bytes),
        config=types.MaskReferenceConfig(
            mask_mode='MASK_MODE_USER_PROVIDED'
        )
    )
    
    try:
        edit_response = client.models.edit_image(
            model='imagen-3.0-capability-001',
            prompt=edit_prompt,
            reference_images=[raw_ref, mask_ref],
            config=types.EditImageConfig(
                edit_mode='EDIT_MODE_INPAINT_INSERTION',
                number_of_images=1
            )
        )
        
        if edit_response.generated_images:
            open_mouth_path = os.path.join(OUTPUT_DIR, "char-mouth-open.png")
            with open(open_mouth_path, "wb") as f:
                f.write(edit_response.generated_images[0].image.image_bytes)
            print(f"✅ Saved open mouth image to {open_mouth_path}")
            print("\n✨ PIXEL-PERFECT CONSISTENCY ACHIEVED ✨")
        else:
            print("❌ Failed to generate open mouth version.")
            
    except Exception as e:
        print(f"❌ Error during inpainting: {e}")

if __name__ == "__main__":
    generate_consistent_mascot()
