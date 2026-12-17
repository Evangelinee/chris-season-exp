# Unwrapping 2027 — The Little Things
Phase 1 | static Christmas home | feature/phase-1-home

Open Home.blend in Blender 4.3.2. The four textures are packed. Select a camera in the Outliner and press Ctrl + Numpad 0, then F12. For a quick review see the six supplied PNGs. Homecoming shows the cutaway, Fireside the lounge, Baking the kitchen, Midnight the sisters' room, Bethlehem the candlelit figures and Supper the dining table.

## Reproduction
In an extracted working copy, run from this directory. The script overwrites Home.blend and preview PNGs. It starts a clean scene in the background Blender process. Use -- --draft after scene.py for 640 × 360 checks.
    
    blender -b -P scene.py
    python denoise.py Homecoming.png Fireside.png Baking.png Midnight.png Bethlehem.png Supper.png

The second step requires Python 3, NumPy, Pillow and oidnDenoise from Intel Open Image Denoise 2.3.3 on PATH. It replaces the raw renders with noise-reduced copies. For example on Linux, export PATH="/path/to/oidn-2.3.3.x86_64.linux/bin:$PATH". The supplied previews already have this pass. OIDN filters noise in rendered pixels. No training, synthetic photos, video generation or cloud service is involved. Cycles CPU, 12 samples, 4 bounces, AgX, 1600 × 900, seed 2027 for geometry. For cleaner future close-ups use more samples. The render settings are for still review only.

## Sources
The local main branch preserves the provided little-things-starter.zip contents. The feature branch replaces its simple blockout generator and extends the resulting house with the new rooms. Geometry including the car, trees, toy train and carved-style figures is created by scene.py. No imported character models. The four 1K diffuse JPGs below are from Poly Haven under CC0 1.0, downloaded using the asset metadata at https://api.polyhaven.com/files/{id}. The filenames match the asset IDs. Checked against the supplied MD5 digests. See https://polyhaven.com/license and https://creativecommons.org/publicdomain/zero/1.0/.

- https://polyhaven.com/a/wood_floor_deck — flooring
- https://polyhaven.com/a/wood_table_001 — woodwork, furniture, stable
- https://polyhaven.com/a/red_brick — fireplace and hearth
- https://polyhaven.com/a/fabric_leather_02 — sofa

Tools, not redistributed: Blender with Cycles and Python API (https://www.blender.org/about/license/ GPL, Cycles Apache 2.0), Python (PSF), NumPy (BSD-3-Clause), Pillow (HPND), Intel Open Image Denoise (Apache 2.0, https://github.com/RenderKit/oidn/releases/tag/v2.3.3), Git (GPLv2), ImageMagick (ImageMagick License, contact sheet review). No paid calls or subscriptions. Proxima-1 was a reference only.

## Review notes
This is a miniature open-front set. Windows use night backdrops and the TV is off. Food, textiles, the car and nativity figurines are stylized. The car has no detailed cabin. Doors and props are static and require rigging before interaction. No people, animation, audio or browser code in this phase. See PROMPT.md for the approved scope of the brief, pending review at each phase.

