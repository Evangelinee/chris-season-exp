# Unwrapping 2027 — Narrated interior study

Phase 3 review on feature/phase-3-realism. Extract the realism folder in the project root beside Home.blend. This builds on the Phase 1 shell, hearth, gifts, windows and tree and the existing Phase 3 film. The new shots are an alternative dining and living room staging. Winter.blend contains the three cameras, separate from the existing family animation. The camera marker order differs from the edit. The full review retains 81 seconds of the earlier stylized animation. The newly rendered 9 seconds appear at 0, 27 and 42 seconds. The earlier people, fireplace and props still look stylized. No final 30 fps master or web changes in this pass.

## Build

Use a fresh directory on Linux. Install Blender 4.3.2, FFmpeg 7 with libx264, curl, Intel Open Image Denoise 2.3.3 (oidnDenoise on PATH), Python 3.12 and the packages below. Start with the previous Phase 3 project. Supply Little-Things-HD.mp4 in the root or generate it with sh phase3/build.sh as described in Phase3.md. If using the downloadable source archive with the packed Winter.blend and WAV files, the four lines between the optional labels may be skipped.

    python -m pip install numpy scipy pillow kokoro-onnx==0.6.1
    cd realism
    # Optional when packed project and music are available
    (cd .. && python phase3/score.py)
    python fetch.py
    python textures.py
    blender -b ../Home.blend --python-exit-code 1 -P winter.py
    # End optional rebuild
    blender -b Winter.blend --python-exit-code 1 -P film.py
    bash clean_frames.sh
    bash models.sh
    python voice.py
    python mix.py
    bash edit.sh

Rendering resumes from frames/ and clear/. Empty these folders when revising the scene. To change a line in voice.py remove the corresponding zero-based takes/N.wav before rerunning voice.py and mix.py. Precomputed takes are included in the downloadable package so model download and voice.py may also be skipped for the existing script. December.mp4 is the standalone study. LittleThings.mp4 uses the previous movie and the new inserts. Both include switchable English captions. Audio is stereo AAC. The score dips under speech. The cut uses native 1920 by 1080 Cycles frames, 12 poses per second in the inserts, 15 elsewhere. Two samples per pixel and CPU denoising keep the proof practical but can cause shimmer or softness. For a cleaner render increase s.cycles.samples in film.py. No AI photography or image-to-video. Proxima-1 inspired the project and was not used in production.

## Credits and licensing

All Poly Haven models and maps are CC0 1.0 (https://polyhaven.com/license and https://creativecommons.org/publicdomain/zero/1.0/). Each source is https://polyhaven.com/a/ followed by the ID below. Download scripts use Poly Haven metadata and MD5 checks. Texture maps use 1K JPG diffuse, roughness and OpenGL normal. Models are 1K glTF. The scripts arrange and scale the objects, add procedural linen, lights, greenery, cocoa and glazing, and reuse original home geometry.

Models

- https://polyhaven.com/a/strawberry_chocolate_cake
- https://polyhaven.com/a/wooden_spoon
- https://polyhaven.com/a/wooden_bowl_01
- https://polyhaven.com/a/brass_candleholders
- https://polyhaven.com/a/croissant
- https://polyhaven.com/a/sofa_03
- https://polyhaven.com/a/wooden_cutting_board
- https://polyhaven.com/a/food_apple_01
- https://polyhaven.com/a/lemon
- https://polyhaven.com/a/jug_01
- https://polyhaven.com/a/potted_plant_01
- https://polyhaven.com/a/modern_coffee_table_01
- https://polyhaven.com/a/carved_wooden_plate
- https://polyhaven.com/a/wicker_basket_01

Surfaces

- https://polyhaven.com/a/wood_table_001
- https://polyhaven.com/a/dark_wood
- https://polyhaven.com/a/plastered_wall_02
- https://polyhaven.com/a/red_brick
- https://polyhaven.com/a/wood_floor_deck

Voice is synthetic AF Heart from Kokoro 82M v1.0 (Apache 2.0, https://huggingface.co/hexgrad/Kokoro-82M), using kokoro-onnx (MIT, https://github.com/thewh1teagle/kokoro-onnx), ONNX Runtime (MIT) and eSpeak NG (GPLv3). Models are downloaded separately with SHA-256 verification. No voice cloning or training. Original script adapted from the author's December post with imagined holiday details. The arrangement of Franz Gruber's public domain Silent Night and the synthesized effects are original to this project. Laughter(s) by sagetyrtle, CC0, https://commons.wikimedia.org/wiki/File:Laughter(s).ogg is edited in the long mix. See Phase3.md for all earlier tool and asset credits. The other tools used here include Blender (GPL), Cycles and OIDN (Apache 2.0), FFmpeg with x264 (GPL build), Python (PSF), SciPy and NumPy (BSD), Pillow (HPND), curl (curl license), Git (GPLv2) and Bash (GPLv3+).
