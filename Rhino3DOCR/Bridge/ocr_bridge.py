"""Run the OCR workflow bundled alongside the Rhino plug-in."""

from contextlib import contextmanager
from pathlib import Path
from runpy import run_path
import sys
import traceback

import Rhino
import rhinoscriptsyntax as rs

TITLE = "Rhino 3D OCR"
VERSION = "0.8.3"
ENGINE = Path(__file__).resolve().parent / "engine"
HOST_MODULES = ("ocr_protocol", "portable_paths", "rhino_geometry")


@contextmanager
def engine_imports():
    # Rhino keeps imported Python modules for the session. Keep the older
    # portable install and the packaged build independent when used together.
    previous_path = sys.path[:]
    previous_modules = {key: sys.modules.pop(key) for key in HOST_MODULES if key in sys.modules}
    sys.path.insert(0, str(ENGINE))
    try:
        yield
    finally:
        sys.path[:] = previous_path
        for key in HOST_MODULES:
            sys.modules.pop(key, None)
        sys.modules.update(previous_modules)


def report(message, detail=None):
    Rhino.RhinoApp.WriteLine("[{}] {}".format(TITLE, detail or message))
    rs.MessageBox(message, 0, TITLE)


def run(action):
    entry = ENGINE / ("rhino_find.py" if action == "find" else "Rhino3DOCR.py")
    if not entry.is_file():
        report("OCR 程序文件缺失。请从完整 .yak 重新安装插件。",
               "OCR 程序文件缺失。路径 {}".format(entry))
        return

    Rhino.RhinoApp.WriteLine("[{}] 插件 {} · {}".format(TITLE, VERSION, ENGINE))
    try:
        if action == "find":
            run_path(str(entry), run_name="__main__")
        else:
            with engine_imports():
                workflow = run_path(str(entry))
                try:
                    workflow["main"]()
                except workflow["OcrError"] as exc:
                    report(str(exc))
    except Exception:
        report("插件调用失败。请按 F2 查看命令历史。", traceback.format_exc())
