import gradio as gr
import keyring
from PIL import Image
import numpy as np
import os

# ==========================================
# 1. SECURITY & SETTINGS
# ==========================================
APP_NAME = "ScanFlash_Alpha"

def save_api_key(api_key):
    """Securely saves the Gemini API key to the user's OS vault (Windows/Mac/Linux)."""
    if api_key:
        keyring.set_password(APP_NAME, "gemini_key", api_key)
        return "✅ Key securely saved to your operating system's encrypted vault!"
    return "⚠️ Please enter a key."

def load_api_key():
    """Retrieves the key securely for AI tagging."""
    return keyring.get_password(APP_NAME, "gemini_key")

def optimize_images(image_paths, max_size=1024):
    """Safeguard: Downscale images to prevent the user's computer from crashing."""
    optimized_imgs = []
    for path in image_paths:
        img = Image.open(path)
        img.thumbnail((max_size, max_size))
        optimized_imgs.append(np.array(img))
    return optimized_imgs

# ==========================================
# 2. AI ENGINE PLACEHOLDERS (For Developers)
# ==========================================
# Developers who clone this Git repo will replace these mock functions 
# with the actual DUSt3R, SAM, and Gemini API code.

def ai_remove_background(optimized_images):
    """DEV NOTE: Plug in Meta's Segment Anything Model (SAM) here."""
    return optimized_images # Returning original images for the skeleton

def ai_generate_3d_mesh(clean_images):
    """DEV NOTE: Plug in DUSt3R Point Cloud -> Open3D Poisson Mesh here."""
    output_path = "scanflash_export.stl"
    # Create a dummy STL file so the UI works
    with open(output_path, 'w') as f:
        f.write("solid mock_object\n  facet normal 0 0 0\n    outer loop\n      vertex 0 0 0\n    endloop\n  endfacet\nendsolid mock_object")
    return output_path

def ai_tag_with_gemini(image, api_key):
    """DEV NOTE: Plug in Google Generative AI API here."""
    if not api_key:
        return "Tagging skipped (No API key found)."
    return "['3D-scanned', 'accurate', 'multi-view']"

# ==========================================
# 3. MASTER PIPELINE
# ==========================================
def process_pipeline(files, enable_tagging):
    if not files or len(files) > 6:
        return None, "⚠️ For stability, please upload between 2 and 6 photos."
    
    image_paths = [file.name for file in files]
    
    # Step 1: Throttle & Downscale (Prevents Crashing)
    safe_images = optimize_images(image_paths)
    
    # Step 2: AI Background Removal
    clean_images = ai_remove_background(safe_images)
    
    # Step 3: AI 3D Reconstruction
    final_stl = ai_generate_3d_mesh(clean_images)
    
    # Step 4: Opt-in Cloud Tagging
    tags = "Tagging disabled by user."
    if enable_tagging:
        api_key = load_api_key()
        if api_key:
            tags = ai_tag_with_gemini(clean_images[0], api_key)
        else:
            tags = "⚠️ Could not tag: No API key saved in vault."
            
    return final_stl, tags

# ==========================================
# 4. USER INTERFACE (Gradio)
# ==========================================
with gr.Blocks(theme=gr.themes.Soft()) as scanflash_app:
    gr.Markdown("# 📸 ScanFlash: Secure Local 3D Scanner")
    gr.Markdown("Upload overlapping photos of your object. We remove the background and calculate true 3D space locally.")
    
    with gr.Tab("3D Scanner"):
        with gr.Row():
            with gr.Column():
                input_files = gr.File(label="1. Upload Object Photos (2 to 6 max)", file_count="multiple", file_types=["image"])
                enable_ai = gr.Checkbox(label="2. Enable Opt-in Gemini Tagging (Sends 1 image to Cloud)", value=False)
                generate_btn = gr.Button("🚀 Generate 3D Model", variant="primary")
                
            with gr.Column():
                output_stl = gr.File(label="3. Download Final STL")
                output_tags = gr.Textbox(label="Object Tags")

        generate_btn.click(
            process_pipeline, 
            inputs=[input_files, enable_ai], 
            outputs=[output_stl, output_tags]
        )
        
    with gr.Tab("Security & Settings"):
        gr.Markdown("### 🔒 API Key Vault")
        gr.Markdown("Your API key is never saved in our files. It is encrypted directly into your Operating System's credential manager.")
        api_key_input = gr.Textbox(label="Enter Gemini API Key", type="password")
        save_key_btn = gr.Button("Save Key Securely")
        key_status = gr.Textbox(label="Status", interactive=False)
        
        save_key_btn.click(save_api_key, inputs=[api_key_input], outputs=[key_status])

# ==========================================
# 5. SECURE LOCAL DEPLOYMENT
# ==========================================
if __name__ == "__main__":
    scanflash_app.launch(
        server_name="127.0.0.1", # STRICT: Only accessible by this computer
        server_port=7860,
        share=False,             # STRICT: No public internet links
        inbrowser=True           # Auto-opens in local browser
    )
