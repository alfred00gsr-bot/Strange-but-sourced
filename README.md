# Strange But Sourced
Original animated history Shorts. `kit/sbs.py` draws the style (1080x1920, 30 fps), `stories/` holds one script per Short, `videos/` holds finished files.
Voice: Kokoro v1.0, `am_michael`, speed 1.12 (models from the kokoro-onnx GitHub release; set KOKORO to their folder).
Needs: pip install kokoro-onnx soundfile cairocffi numpy, plus ffmpeg and the Anton and Inter fonts.
Key frames: `python3 stories/NAME.py`. Full render: `python3 stories/NAME.py full videos/NAME.mp4`.
Rules: two solid sources per story, sources on screen, its own scenes for every story.
