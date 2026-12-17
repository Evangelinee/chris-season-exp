# Phase 3 • A little room

The new review has no speech or captions. Room.txt is an unrecorded draft. The title is reserved for the final phase. The original instrumental performance of Silent Night plays alone from 60 to 72 seconds. The two equal-time stems crossfade over the adjoining seconds. See Phase3.md for credits, including CC0 laughter by sagetyrtle.

Run from the previous project root after generating the Phase 3 cache and soundtrack using phase3/build.sh and the 108 clean frames using realism/README.md. Retain the earlier project files. Install moderngl 5.13, glcontext, NumPy, Pillow, Mesa EGL and FFmpeg with libx264. Start with an empty qframes directory if changing the shots.

    LP_NUM_THREADS=6 python realism/qrender.py
    bash realism/qfinish.sh

The 15 fps review uses 2560 × 1440 output with CRF 14 H.264. 81 seconds use native QHD geometry renders with a new eased camera arc, dolly and optical target calculated in world space from the existing Blender animation. The camera moves back for the last shot. The three earlier Cycles shots at 0, 27 and 42 seconds use the clean 1080p sources resized with Lanczos and held from 12 to 15 fps. The earlier character designs, movement, object interactions and scene layout remain unchanged. No new physics simulation. Proxima-1 is a visual reference only.
