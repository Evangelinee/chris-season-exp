# Unwrapping 2027 — The Little Things
## Phase 2 • Animation review

Play Moments-preview.mp4 for a silent 30-second timing check. It samples every ninth frame at 10 distinct poses per second, then repeats frames for 30 fps playback. This runs three times faster than the 90-second Blender timeline. It is a 480 × 270 preview with 3–5 Cycles samples per frame, so fine details can soften or shimmer. Judge pacing at normal speed in Blender.

Open Moments.blend in Blender 4.3.2. Use Numpad 0 for the active camera and Space to play. Use Timeline → Playback → Sync → Frame Dropping on slower machines. The project has 2,700 frames at 30 fps and 16 camera markers. The six Phase 1 inspection cameras are still available. All four surface textures are packed.

| Scene | Blender time | Preview time | What to review |
|---|---|---|---|
| Home for the holidays | 0–18s | 0–6s | Putting a sweater into the case, reversing up the drive, family waving |
| Baking together | 18–30s | 6–10s | Stirring, laughing, placing the last berry |
| Movie night | 30–36s | 10–12s | Shared sofa and blankets, miniature snowman film |
| Staying up late | 36–42s | 12–14s | Sisters turn to each other and gesture |
| Family time | 42–66s | 14–22s | Supper, toy train, passing a gift, singing beside the piano |
| Bethlehem | 66–72s | 22–24s | A moving light casts shadows of the original crèche figures onto translucent paper |
| Gratitude | 72–90s | 24–30s | Prayer, a heart drawn beside a journal entry and the clock reaching midnight |

## Rebuild

From the folder containing the Phase 1 scene.py, denoise.py and four JPGs, run the following in a clean working copy. Keep the preview folders empty for a changed cut. The preview renderer skips existing files for interrupted renders. The generator overwrites Moments.blend.

    blender -b --python-exit-code 1 -P moments.py
    blender -b Moments.blend --python-exit-code 1 -P review.py
    python3 clean.py
    sh encode.sh

The first command runs the existing home generator up to its original export, then adds new collections, character controllers, lighting and shot markers. It leaves Home.blend intact. Each sister has a consistent model instantiated per shot. Arm segments follow hand targets with an analytic elbow bend. The editable channels are ordinary Blender object keyframes, including visibility keys to isolate each tableau. Review a single raw frame with blender -b Moments.blend -P review.py -- 1711. For the 90-second timeline use Blender's Render Animation in a separate output directory. The saved scene uses CPU Cycles at 1920 × 1080. That full render has not been produced for this review.

## Sources and limitations

All added meshes, poses and the original miniature TV sequence are made in Python with Blender. No photos, generative imagery, third-party characters, paid services or motion data. Proxima-1 was a creative reference only. Mixamo was not used. There is no face scan, neural training or speech track. The optional Intel OIDN pass removes Monte Carlo noise from the rendered frames. See the Phase 1 notes for texture IDs and licenses. Poly Haven assets are CC0 (https://polyhaven.com/license).

Tools used for production and checking, not redistributed: Blender 4.3.2 (GPL), Python (PSF), Pillow (HPND), NumPy (BSD-3-Clause), Intel Open Image Denoise 2.3.3 (Apache-2.0), FFmpeg with libx264 (GPL build), Git (GPLv2) and ImageMagick (ImageMagick License). Add oidnDenoise and ffmpeg to PATH. Use a POSIX shell for encode.sh.

This is a stylized motion study. Hands and faces are simplified, fabric is fixed and some reaches stretch. The trip is condensed into a driveway arrival. Props are staged across cuts. Laughter, conversation and singing are conveyed through movement without lip sync. Continuous camera travel, detailed effects, licensed audio, interactive controls and final titles remain for later phases.
