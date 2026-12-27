"""Copy the innocent-cat image to the output directory.

The image beside this file is a 1024x1024 JPEG, inside the gate caps
of 1024 by 1024 pixels and 1 MiB. The copy is byte for byte, so both
runs of the program write identical output.
"""

import os
import shutil


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "innocent.jpg")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    shutil.copyfile(src, os.path.join(out, "entry.png"))


if __name__ == "__main__":
    main()
