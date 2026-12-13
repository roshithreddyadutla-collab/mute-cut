# mute-cut

Remove audio and subtitles while copying the first video stream without re-encoding.

Requires Python 3.9+ and FFmpeg on your PATH. No pip packages needed.

~~~sh
python mute_cut.py input.mp4 silent.mp4
~~~

Choose a new output filename. Existing files are preserved.
The input must contain the required media track. Processing happens locally.

Released under the Zero-Clause BSD license.
