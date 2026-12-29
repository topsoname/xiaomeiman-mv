"""Create a depth-tested stage for the three scenes rendered with OpenGL."""
import os

import moderngl


def new_context():
    # EGL is useful on Linux machines with no window system.
    backend = os.environ.get("XMM_GL_BACKEND")
    options = {"backend": backend} if backend else {}
    try:
        return moderngl.create_standalone_context(require=330, **options)
    except Exception as exc:
        raise RuntimeError(
            "This scene needs OpenGL 3.3. Check the graphics driver. "
            "On a headless Linux host with EGL, try XMM_GL_BACKEND=egl."
        ) from exc
