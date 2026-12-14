import base64
from io import BytesIO
from pathlib import Path
from runpy import run_path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import shutil
import sys
import unittest
from unittest.mock import Mock, patch
from xml.etree import ElementTree as ET

from PIL import Image


PROJECT = Path(__file__).resolve().parents[1] / "Rhino3DOCR"


class NativeEntryTests(unittest.TestCase):
    def setUp(self):
        scratch = TemporaryDirectory(prefix="Rhino OCR 中文 & ")
        self.addCleanup(scratch.cleanup)
        root = Path(scratch.name).resolve()
        self.plugin = root / "Yak Package"
        shutil.copytree(PROJECT / "Bridge", self.plugin)
        self.code = self.plugin / "engine"
        self.code.mkdir()
        self.rs = SimpleNamespace(MessageBox=Mock())
        self.app = SimpleNamespace(WriteLine=Mock())
        modules = patch.dict(sys.modules, {"Rhino": SimpleNamespace(RhinoApp=self.app),
                                           "rhinoscriptsyntax": self.rs})
        modules.start()
        self.addCleanup(modules.stop)

    def run_entry(self, name):
        run_path(str(self.plugin / name), run_name="__main__")

    def test_recognize_uses_own_engine_without_touching_old_imports_or_aliases(self):
        (self.code / "ocr_protocol.py").write_text("VERSION = 'bundled'\n", encoding="utf-8")
        (self.code / "Rhino3DOCR.py").write_text(
            "from Rhino import RhinoApp\n"
            "from ocr_protocol import VERSION\n"
            "class OcrError(Exception): pass\n"
            "def main(): RhinoApp.WriteLine(VERSION)\n"
            "if __name__ == '__main__': raise AssertionError('legacy entry invoked')\n",
            encoding="utf-8",
        )
        old_protocol = SimpleNamespace(VERSION="portable")
        with patch.dict(sys.modules, {"ocr_protocol": old_protocol}):
            self.run_entry("Recognize.py")
            self.assertIs(sys.modules["ocr_protocol"], old_protocol)
        self.app.WriteLine.assert_any_call("bundled")
        self.rs.MessageBox.assert_not_called()

    def test_find_executes_the_modeless_original_entry(self):
        (self.code / "rhino_find.py").write_text(
            "from Rhino import RhinoApp\n"
            "if __name__ == '__main__': RhinoApp.WriteLine('find ran')\n",
            encoding="utf-8",
        )
        self.run_entry("Find.py")
        self.app.WriteLine.assert_any_call("find ran")
        self.rs.MessageBox.assert_not_called()

    def test_missing_engine_explains_how_to_restore_the_backend(self):
        self.code.rmdir()
        self.run_entry("Recognize.py")
        message = self.rs.MessageBox.call_args.args[0]
        self.assertIn(".yak", message)
        self.assertIn(str(self.code / "Rhino3DOCR.py"), self.app.WriteLine.call_args.args[0])

    def test_workflow_error_keeps_actionable_message(self):
        (self.code / "Rhino3DOCR.py").write_text(
            "class OcrError(Exception): pass\n"
            "def main(): raise OcrError('请运行 Check.cmd')\n",
            encoding="utf-8",
        )
        self.run_entry("Recognize.py")
        self.assertIn("Check.cmd", self.rs.MessageBox.call_args.args[0])

    def test_unexpected_failure_leaves_traceback_in_f2(self):
        (self.code / "rhino_find.py").write_text("raise ValueError('details for F2')\n", encoding="utf-8")
        self.run_entry("Find.py")
        self.assertIn("F2", self.rs.MessageBox.call_args.args[0])
        self.assertIn("ValueError: details for F2", self.app.WriteLine.call_args.args[0])


class ToolbarTests(unittest.TestCase):
    def test_two_buttons_resolve_command_and_icon_at_each_size(self):
        root = ET.parse(PROJECT / "Assets" / "Rhino3DOCRYak.rui").getroot()
        toolbar = root.find("./tool_bars/tool_bar")
        self.assertEqual(root.findtext(".//tool_bar_group_item/tool_bar_id"), toolbar.attrib["guid"])
        macros = {item.attrib["guid"]: item for item in root.findall("./macros/macro_item")}
        buttons = [macros[item.findtext("left_macro_id")] for item in toolbar.findall("tool_bar_item")]
        self.assertEqual([macro.findtext("script") for macro in buttons],
                         ["_OCR", "_OCRFind"])
        code = (PROJECT / "Plugin.cs").read_text(encoding="utf-8")
        self.assertIn(root.attrib["plug_in_guid"], code)
        for size, tag in ((16, "small_bitmap"), (24, "normal_bitmap"), (32, "large_bitmap")):
            strip = root.find("./bitmaps/" + tag)
            image = Image.open(BytesIO(base64.b64decode(strip.findtext("bitmap"))))
            self.assertEqual(image.size, (size * 2, size))
            items = {item.attrib["guid"]: int(item.attrib["index"]) for item in strip.findall("bitmap_item")}
            self.assertEqual([items[macro.attrib["bitmap_id"]] for macro in buttons], [0, 1])
            self.assertNotEqual(image.getpixel((size // 2, size - 4)),
                                image.getpixel((size + size // 2, size - 4)))


if __name__ == "__main__":
    unittest.main()
