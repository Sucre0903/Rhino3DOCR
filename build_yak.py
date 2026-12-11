"""Build the Windows distribution from the verified 0.7.4 dependency inputs."""

import argparse
import hashlib
from pathlib import Path, PurePosixPath
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile, ZIP_DEFLATED


SOURCE = Path(__file__).resolve().parent
BASE_VERSION = "0.7.4"
BASE_SHA256 = "948e13a9173f882393e491a5b0b7096d3fb40b44b196a1fd93d1216058d74d1c"
PREVIOUS_YAK_SHA256 = "0c3f7701ba1bfff708db8d364054b69da140c1b5cbfc0099e566fc4814850c41"
PLUGIN_FILES = ("Rhino3DOCRYak.rhp", "Rhino3DOCRYak.rui", "Recognize.py", "Find.py", "ocr_bridge.py")


def extract_baseline(archive_path, output):
    if hashlib.sha256(archive_path.read_bytes()).hexdigest() != BASE_SHA256:
        raise ValueError("Expected the tested OCR-0.7.4-Update.zip")
    output.mkdir()
    with ZipFile(archive_path) as archive:
        prefix = ("versions", BASE_VERSION)
        for entry in archive.infolist():
            parts = PurePosixPath(entry.filename).parts
            if entry.is_dir() or parts[:2] != prefix:
                continue
            destination = output.joinpath(*parts[2:])
            destination.parent.mkdir(parents=True, exist_ok=True)
            with archive.open(entry) as data, destination.open("xb") as stream:
                shutil.copyfileobj(data, stream)


def save_sources(output, baseline):
    with ZipFile(output, "w", ZIP_DEFLATED, compresslevel=6) as archive:
        for item in sorted(SOURCE.rglob("*")):
            name = item.relative_to(SOURCE)
            if (item.is_file() and item != baseline
                    and name.as_posix() != "OCR-0.7.4-Update.zip"
                    and not {"bin", "obj", "__pycache__"}.intersection(name.parts)):
                archive.write(item, name.as_posix())
        archive.write(baseline, "OCR-0.7.4-Update.zip")


def add_documentation(output, baseline):
    install_text = (SOURCE / "Start.txt").read_text(encoding="utf-8")
    (output / "Start.txt").write_bytes(install_text.replace("\n", "\r\n").encode("utf-8-sig"))
    shutil.copyfile(SOURCE / "TEST-REPORT.md", output / "TEST-REPORT.md")
    save_sources(output / "Source.zip", baseline)


def configure_check(engine):
    check_script = (SOURCE / "Check.cmd").read_text(encoding="ascii")
    (engine / "Check.cmd").write_bytes(check_script.replace("\n", "\r\n").encode("ascii"))
    runner = engine / "check_portable.py"
    text = runner.read_text(encoding="utf-8")
    old = next((message for message in (
        "安装命令后，可在 Rhino 8 输入 Rhino3DOCR。",
        "重启 Rhino 后，可在「3D OCR」工具栏点「识别」，或输入 RhinoOcr。",
    ) if message in text), "")
    if not old or text.count(old) != 1:
        raise ValueError("Unexpected Check.cmd completion message")
    runner.write_text(text.replace(old, "重启 Rhino 后，可在「3D OCR」工具栏点「识别」，或输入 OCR。"),
                      encoding="utf-8")


def stage_engine_from_dependencies(output, args):
    with TemporaryDirectory(dir=output.parent, prefix="baseline-") as temp:
        base = Path(temp) / "0.7.4"
        extract_baseline(args.baseline, base)
        sys.path.insert(0, str(base))
        try:
            from build_windows import stage_bundle

            stage_bundle(output, args)
        finally:
            sys.path.remove(str(base))


def stage_engine_from_previous_release(output, previous):
    with previous.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != PREVIOUS_YAK_SHA256:
            raise ValueError("Expected the verified rhino3docr 0.8.2 Yak package")
    with ZipFile(previous) as archive:
        engine_entries = [name for name in archive.namelist() if name.startswith("engine/")]
        archive.extractall(output.parent, engine_entries)


def stage_package(output, args):
    output.mkdir()
    if args.previous_yak:
        stage_engine_from_previous_release(output / "engine", args.previous_yak)
    else:
        stage_engine_from_dependencies(output / "engine", args)
    for name in PLUGIN_FILES:
        shutil.copyfile(args.plugin_bin / name, output / name)
    shutil.copyfile(SOURCE / "manifest.yml", output / "manifest.yml")
    from generate_toolbar import icon

    icon("Recognize", 64).save(output / "icon.png")
    configure_check(output / "engine")
    add_documentation(output, args.baseline)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("baseline", "plugin-bin", "yak", "stage"):
        parser.add_argument("--" + name, type=Path, required=True)
    for name in ("previous-yak", "python-archive", "wheelhouse", "model-archives"):
        parser.add_argument("--" + name, type=Path)
    args = parser.parse_args()
    if not args.previous_yak and not (args.python_archive and args.wheelhouse and args.model_archives):
        parser.error("provide --previous-yak or all three dependency inputs")
    for key, value in vars(args).items():
        if value is not None:
            setattr(args, key, value.resolve(strict=key != "stage"))
    with args.baseline.open("rb") as stream:
        if hashlib.file_digest(stream, "sha256").hexdigest() != BASE_SHA256:
            raise ValueError("Expected the tested OCR-0.7.4-Update.zip")
    stage_package(args.stage, args)
    subprocess.run([str(args.yak), "build", "--platform", "win"], cwd=args.stage, check=True)


if __name__ == "__main__":
    main()
