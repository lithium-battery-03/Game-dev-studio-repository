# STUDIO 02 media quality-check

The generator creates five continuous 8-second moving shots at 24 fps (40 seconds total) with an original synthesized soundtrack and persistent concept-only disclaimer.

The GitHub Actions build performs automated checks on the generated media: one-page PDF page counts, MP4 duration via ffprobe, and PDF rendering to PNG previews. It also regenerates the deliverables from `tools/build_studio02.py` so the committed files match the source script.
