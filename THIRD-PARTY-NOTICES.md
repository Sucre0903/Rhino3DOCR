# Third-party notices

The MIT license in this repository applies to original project code only. It does not replace third-party terms.

The v0.8.3 Yak includes CPython 3.12.16 (Windows x64, Python Build Standalone), PaddleOCR 3.3.2, PaddlePaddle 3.2.2, PaddleX 3.3.10 and their dependencies, and three OCR models: `PP-OCRv5_mobile_det`, `PP-OCRv5_mobile_rec` and `en_PP-OCRv5_mobile_rec`. Model archive hashes and runtime sources are recorded in the 0.7.4 baseline's `portable-manifest.json` and `setup_ocr.py`.

Relevant upstream projects:

- [Python Build Standalone](https://github.com/astral-sh/python-build-standalone)
- [CPython](https://github.com/python/cpython)
- [PaddleOCR](https://github.com/PaddlePaddle/PaddleOCR)
- [PaddlePaddle](https://github.com/PaddlePaddle/Paddle)
- [Microsoft Visual C++ redistribution information](https://learn.microsoft.com/en-us/visualstudio/releases/2022/redistribution)

Existing notices in the Yak:
- `engine/licenses/Microsoft-Visual-Cpp-Redistributable.txt`
- `engine/licenses/PaddleOCR-LICENSE.txt`
- `engine/licenses/python-build-standalone-LICENSE.txt`

Python package metadata and associated license files are located under `engine/runtime/Lib/site-packages/`, including vendored dependencies. This summary is not a replacement for those license texts or any required notices, corresponding source or redistribution terms.

RhinoCommon is a build dependency; a licensed installation of Rhino 8 is required to run the plugin.
