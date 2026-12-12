![Rhino 3D OCR — 几何识文](Rhino3DOCR/Assets/cover.png)

<div align="center">

**让几何可读，让文字可寻。**

*Make geometry readable. Make text searchable.*

[Download](https://github.com/Sucre0903/Rhino3DOCR/releases/latest) ·
[Installation](#installation) ·
[Report an issue](https://github.com/Sucre0903/Rhino3DOCR/issues)

**Rhino 8 · Windows x64 · Offline OCR**

</div>

---

## Overview

Text in a Rhino model is not always stored as text. It may exist as curves or other text-shaped geometry — visible in the viewport, but not directly available for text-based search or reuse.

**Rhino 3D OCR** recognizes text-shaped geometry and turns the result into usable information inside Rhino. Review the recognition, write it back to object properties, create editable native Rhino text, and find saved results later.

Designed for practical modeling and design workflows, with the OCR runtime and models bundled in the Yak package.

## Features

| Capability | What it does |
|---|---|
| **Recognize** | Run `OCR` on selected text geometry and review the recognized result. |
| **Review** | Inspect grouped results, orientation and character correspondence before writing them back. |
| **Write back** | Store recognized text in object properties or create editable native Rhino text. |
| **Search & locate** | Run `OCRFind` to search saved OCR text, highlight matches and locate them in the viewport. |

You can start recognition and search from the **3D OCR** toolbar, or use the commands directly. The legacy macros `RhinoOcr` and `RhinoOcrFind` are also retained.

## Workflow

1. **Select** the text-shaped geometry in your Rhino model.
2. **Recognize** it with `OCR`, then review the result.
3. **Save** the recognized content to object properties or create native Rhino text.
4. **Find** saved content later with `OCRFind`; matching objects are highlighted and located in the viewport.

## Installation

**Requirements:** Windows x64 and Rhino 8. Rhino 7, Rhino 9 and macOS have not been validated. You do not need to install a separate OCR Python environment.

1. Download `rhino3docr-0.8.3-rh8_0-win.yak` from [GitHub Releases](https://github.com/Sucre0903/Rhino3DOCR/releases/latest).
2. Save your work and close all Rhino windows.
3. Open PowerShell and run the command below. It assumes Rhino 8 is installed in its default location and the Yak file is in your Downloads folder.

```powershell
& "$env:ProgramFiles\Rhino 8\System\Yak.exe" install "$env:USERPROFILE\Downloads\rhino3docr-0.8.3-rh8_0-win.yak"
```

4. Restart Rhino. Run `OCR` or `OCRFind`, or open the **3D OCR** toolbar.

If your Yak file or Rhino installation is in a different location, adjust the paths in the command.

### Upgrade

To upgrade an existing 0.8.2 installation, close Rhino and install the new Yak using the same command. Test the upgrade on a copy of an important model first. Existing OCR document properties are designed to remain compatible.

### Verify the download

Compare the downloaded Yak's SHA256 with `SHA256SUMS.txt` attached to the same release.

```powershell
Get-FileHash -Algorithm SHA256 "$env:USERPROFILE\Downloads\rhino3docr-0.8.3-rh8_0-win.yak"
```

### Uninstall

In Rhino, open `PackageManager`, go to **Installed**, select `rhino3docr`, and uninstall it. Restart Rhino afterwards. Saved native text and object properties are expected to remain in the document; verify this on a copy if the document is important.

## Offline use

The Yak package includes the OCR runtime and three recognition models. OCR inference can run locally without downloading separate OCR models or installing a separate OCR Python environment.

Rhino may need to initialize its own scripting environment on first use. Complete Rhino's initial setup before testing the plugin in a fully offline environment.

## Troubleshooting

- **The first run does not start:** allow Rhino to complete its own scripting-environment initialization, then try again.
- **Need diagnostic information:** press `F2` in Rhino to inspect command history and plugin messages. The installed package also includes `engine\Check.cmd` to check the bundled runtime.
- **Package details are incomplete:** a locally installed Yak may show limited author, description or icon information in `PackageManager`. If needed, add the folder containing the Yak to `Rhino.Options.PackageManager.Sources` in **Options → Advanced**, separating it from existing entries with a semicolon, then reopen `PackageManager`. See McNeel's [custom package sources guide](https://developer.rhino3d.com/guides/yak/package-sources/).
- **Need help:** open a [GitHub Issue](https://github.com/Sucre0903/Rhino3DOCR/issues). Include your Rhino, Windows and plugin versions, installation method, reproduction steps and relevant `F2` logs. Remove personal paths and confidential model data before sharing logs or files.

## 中文简介

**几何识文，让几何可读，让文字可寻。**

Rhino 3D OCR 是一款面向 Rhino 8 的离线中英文文字几何识别与查找工具。它可以识别模型中的文字几何，供你核对识别结果，再将文字写入物件属性或生成可编辑的 Rhino 原生文字。

- `OCR`：识别选中的文字几何，核对分组、方向与字符对应关系。
- `OCRFind`：搜索已写回的文字，并在视口中高亮和定位匹配对象。
- **3D OCR** 工具栏：直接启动识别与查找。
- 离线识别：OCR 运行时和三个模型已包含在 Yak 安装包中。首次使用前，先完成 Rhino 自身脚本环境初始化。

安装、升级及卸载方法请参阅上方说明。

## Build from source

<details>
<summary>Developer setup and build instructions</summary>

### Reference toolchain

- .NET SDK `8.0.428`
- RhinoCommon `8.0.23304.9001`
- Target framework: `net48`
- Python `3.12`
- Pillow
- Yak CLI `0.15.1`

### Build and test

Run these commands from a clean source export:

```powershell
dotnet build Rhino3DOCR/Rhino3DOCR.csproj -c Release
python -m pip install Pillow
python -m unittest discover -s tests -v
```

### Package the v0.8.3 update

The v0.8.3 entry-point update can reuse the unchanged OCR engine from a verified 0.8.2 Yak. Keep the previous Yak, build inputs and staging directory outside the source export.

```powershell
python build_yak.py --baseline OCR-0.7.4-Update.zip --plugin-bin Rhino3DOCR/bin/Release/net48 --previous-yak "PATH_TO_0.8.2_YAK" --yak "PATH_TO_YAK" --stage "NEW_PACKAGE_DIRECTORY"
```

Expected SHA256 of the 0.8.2 Yak:

`0c3f7701ba1bfff708db8d364054b69da140c1b5cbfc0099e566fc4814850c41`

Expected SHA256 of `OCR-0.7.4-Update.zip`:

`948e13a9173f882393e491a5b0b7096d3fb40b44b196a1fd93d1216058d74d1c`

For a full dependency build, obtain the CPython archive, Windows wheels and model archives described by the baseline's `requirements-win64.txt`, `portable-manifest.json` and `setup_ocr.py`:

```powershell
python build_yak.py --baseline OCR-0.7.4-Update.zip --plugin-bin Rhino3DOCR/bin/Release/net48 --python-archive "PATH_TO_CPYTHON_TAR" --wheelhouse "PATH_TO_WHEELS" --model-archives "PATH_TO_MODEL_TARS" --yak "PATH_TO_YAK" --stage "NEW_PACKAGE_DIRECTORY"
```

**Packaging note:** `build_yak.py` recursively copies source files. Do not package directly from a Git working tree. Export the intended commit to a clean directory, and keep `.git`, local build outputs, input archives and staging directories outside that export. Inspect the generated `Source.zip` before distributing the Yak.

Ordinary wheel hashes are not fully pinned, so a rebuilt Yak is not guaranteed to be byte-identical to an earlier package. Test and calculate a new SHA256 for every release.

`tests/AssemblyIdentity` is a historical upgrade check that requires the 0.8.0, 0.8.2 and 0.8.3 RHP inputs. The Python entry and toolbar tests do not replace acceptance testing in Rhino.

</details>

## License

Original project code is licensed under the [MIT License](LICENSE), copyright © 2026 Qin Xu.

Third-party libraries, runtime components, OCR models and bundled resources remain subject to their respective licenses and redistribution terms. See [THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md).

---

<div align="center">

**Rhino 3D OCR · 几何识文**

*A SUCRE Design Tool*

</div>
