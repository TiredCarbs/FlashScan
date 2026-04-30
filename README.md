# 📸 ScanFlash (Alpha)

**ScanFlash** is a privacy-first, open-source, local 3D scanning app. It enables users to upload 2D pictures, mark objects, strip away the background, and render an STL file compatible with Blender. 

Our core philosophy is **Privacy & Safety First**. All 3D processing is done locally to ensure user data never leaves their device unless they explicitly opt-in to AI tagging.

## ✨ Features
- **Local-First Processing:** 3D meshes are generated on your hardware.
- **Opt-In Gemini Tagging:** Connect your own Gemini API key for intelligent object tagging.
- **OS-Level Key Vault:** API keys are secured natively in Windows Credential Manager / macOS Keychain. Zero plain-text storage.
- **Crash-Proof Throttling:** Built-in safeguards to prevent RAM overload during processing.

## 🛠️ For Developers: Help Us Build!
This project is currently in the MVP skeleton phase. We have built the secure UI, the keyring architecture, and the pipeline workflow. We are currently looking for contributors to help integrate the heavy AI logic into the placeholder functions in `app.py`:
1. **Segmentation:** Integrating Meta's SAM (Segment Anything) for batch background removal.
2. **3D Reconstruction:** Integrating NAVER's DUSt3R for transformer-based dense point cloud generation, piped into Open3D Poisson meshing.

## 🚀 How to Run Locally
1. Clone this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the app: `python app.py`
4. The secure interface will automatically open in your browser at `http://127.0.0.1:7860`.

## 🛡️ License
MIT License - Free to use, modify, and distribute.
