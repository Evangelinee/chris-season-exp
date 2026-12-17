# Unwrapping 2027 — The Little Things
## Phase 3 · Cinema and the interactive house

The feature branch extends the Phase 2 project. Leave the earlier branches intact. The source archive unpacks into phase3/ next to Moments.blend, denoise.py and the four Phase 1 JPGs. The compiled browser file runs separately without a server. No sign-in, paid service or external data is required at runtime.

### Watch and explore

- Little-Things-HD.mp4 is the separately delivered 90-second review at native 1920 × 1080 and 15 distinct frames per second. Playback is normal speed. The approved animation runs on a 30 fps timeline. This proof samples every second frame to keep the render practical. There is no frame enlargement, interpolated video or motion blur. The renderer interpolates 3D transforms between sampled poses. The final 30 fps master and closing title belong to Phase 4.
- Open Little-Things.html in a current browser that supports WebGL 2 and DecompressionStream. On mobile, save the file and use a full browser. Some file viewers block scripts. Drag to orbit, pinch or scroll to zoom, use the arrows or Explore rooms, and reset with ↺. Music starts after a tap. Lights switches the fairy lights and dims the room. Open gift takes you under the tree. Tap parcels, move them by dragging and tap again to close. The nine views are posed moments from the film. There is no collision detection. Extreme rotations can look through the cutaway set. Software graphics mode reduces shadow work and continuous redraws.
- Christmas.blend has the 2,700-frame animation, 20 camera markers, four packed texture maps and a packed soundtrack. In Blender 4.3.2 use Numpad 0 and Space. Frame dropping can help a slow viewport. For accurate sound use the MP4. The Blender speaker is for review. The MP4 uses a direct stereo mix. New elements include animated curtains, steam, candle and tree lights, a baking insert and travelling cameras. Camera moves are connected by cuts between the different stagings. This is not a single uninterrupted tracking shot.

### Rebuild in a working copy

Use Blender 4.3.2 with Cycles, Python 3.12, NumPy, SciPy, Pillow, ModernGL 5.13 and glcontext, an OpenGL 3.3 EGL driver and FFmpeg with libx264 and AAC. Linux with Mesa llvmpipe is supported. With the original Phase 2 files in place run:

    python3 -m pip install numpy scipy pillow moderngl glcontext
    sh phase3/build.sh

The script writes Cinema.blend, Christmas.blend, audio files, the website and the HD proof. Generated working folders are cache/, hd/ and rushes/. Start with empty working folders when changing the animation. Existing numbered rushes are reused to resume rendering. The source is deterministic except for platform-specific rendering and encoding differences. The cache is regenerated, not redistributed. For a separate native Cycles comparison still run:

    blender -b Moments.blend -P phase3/still.py -- 613
    python3 denoise.py hd/0613.png

The optional second command uses Intel Open Image Denoise on PATH. The motion proof does not use this filter. The proof uses a custom rasterizer with projected shadows, depth shading, textured surfaces, procedural highlights and glow. It can differ from Cycles, particularly in indirect light and shiny surfaces. Small edges may shimmer. Props and hands remain simplified. Steam and candle motion are stylized. The new camera paths alternate between close views and the complete house. The family trip remains a driveway arrival.

### Source and rights

All new scene motion, 3D models, shader code, music performance and procedural Foley are made for this project. Proxima-1 was an inspiration only. No AI photographs, image-to-video, paid calls, external character models or model training. See Phase 1 documentation for the original assets. The four Poly Haven 1K maps (wood_table_001, wood_floor_deck, red_brick and fabric_leather_02) are CC0, https://polyhaven.com/license.

- The score uses an original synthesized performance of the public-domain 1818 melody Silent Night by Franz Xaver Gruber, with an original introduction. No existing recording of the carol was sampled. The music, percussion, soft rain and rustling are procedural. Laughter is a recording. There is no spoken dialogue.
- Laughter(s).ogg by sagetyrtle, from https://commons.wikimedia.org/wiki/File:Laughter(s).ogg via Freesound. CC0 1.0, https://creativecommons.org/publicdomain/zero/1.0/. Included as Laughter.ogg. Short excerpts were cropped, faded, panned and level-adjusted.
- The offline file includes Three.js 0.160.0 under MIT. Source https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.min.js. Copyright and permission text in Three-LICENSE.txt and in the HTML. The web version uses the instrumental mix alone.
- Tools used, outside of the included Three.js code, are not bundled. Blender (GPL), Cycles (Apache 2.0), Python (PSF), NumPy and SciPy (BSD-3-Clause), Pillow (HPND), ModernGL and glcontext (MIT), Mesa (MIT family), FFmpeg with x264 (GPL build), Intel OIDN (Apache 2.0), Playwright (Apache 2.0), Chromium (BSD-style), ImageMagick (ImageMagick License) and Git (GPLv2).
