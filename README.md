# Love Universe
Offline Python/Kivy romantic animation. Tap the envelope or button, watch a projected 3D particle heart emerge, drag to rotate, and replay. Generic messages only; no letter, names or photos.

Desktop preview: `pip install kivy` then `python main.py`.
Android: upload all files (including .github) to a GitHub repository, open Actions > Build Android APK > Run workflow. If successful, download the artifact, unzip and install the debug APK on Android. Alternatively run `buildozer android debug` on a configured Linux machine.

Status: Python syntax checked only. No Kivy runtime or Android build environment available here. APK and device performance are unverified. Envelope uses layered 2D geometry; heart uses projected 3D points. No audio, roses, pinch zoom or advanced bloom in this version.
