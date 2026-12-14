# ACE-Step local generation for Dompic STUDIO

This folder contains the local Windows launcher and a small localhost bridge. The ACE-Step model itself is downloaded by ACE-Step on first launch and is **not** stored in this GitHub repository.

## What this setup does

- Runs the official ACE-Step 1.5 API on your own Windows PC.
- Hides CUDA devices from PyTorch for this launch, so generation uses CPU rather than the GTX 1070.
- Disables the optional language-model stage for the first CPU-only test.
- Exposes a localhost-only bridge at http://127.0.0.1:8765 so the HTTPS GitHub Pages website can call the local API without needing ACE-Step's API server to handle browser CORS.

No overclocking or voltage changes are performed. The CPU remains at its normal system settings.

## First-time setup

Requirements:
- Windows 10/11
- Git for Windows
- Python 3.11 or 3.12
- The `uv` Python package manager (the ACE-Step setup instructions explain how to install it)
- Approximately 10 GB of free disk space for the core model files; more may be needed for caches and generated audio.

1. Run `start_ace_cpu.bat`. On the first run it clones the official ACE-Step repository and installs its Python dependencies. ACE-Step downloads model weights when it first starts.
2. Keep that window open while generating.
3. In a second terminal, run `start_bridge.bat` from this folder.
4. Open Dompic STUDIO, sign in, open Studio and press Generate.

## Every later run

1. Start `start_ace_cpu.bat` and wait for ACE-Step to finish loading.
2. Start `start_bridge.bat`.
3. Open the website and generate.

The local API is expected at http://127.0.0.1:8001 and the bridge at http://127.0.0.1:8765.

## Important limitations

- CPU-only generation is supported by ACE-Step but is significantly slower than GPU inference. CPU training is not recommended by the ACE-Step documentation.
- This is a local single-PC prototype. The AI is available only while your PC and both server windows are running. It does not provide remote generation for other website visitors.
- The current website integration plays the generated audio in the browser. It does not yet save tracks to Supabase or publish them.
- Model downloads are large and happen outside GitHub. Do not upload model checkpoints to this repository.
- If the ACE-Step API changes its endpoint or response format in a future release, the browser integration may need updating.

## Official project

ACE-Step 1.5: https://github.com/ACE-Step/ACE-Step-1.5  
Installation guide: https://github.com/ACE-Step/ACE-Step-1.5/blob/main/docs/en/INSTALL.md
