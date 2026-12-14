![Rhino 3D OCR — 几何识文](Rhino3DOCR/Assets/cover.png)

<div align="center">

# Rhino 3D OCR · 几何识文

**Make geometry readable. Make text searchable.**  
让几何可读，让文字可寻。

Rhino 8 · Windows x64 · Chinese & English · Offline OCR

[**Download**](https://github.com/Sucre0903/Rhino3DOCR/releases/latest) · [Showcase](#showcase) · [Quick Experience](#quick-experience--快速体验) · [Installation](#installation) · [中文指南](#中文指南) · [Issues](https://github.com/Sucre0903/Rhino3DOCR/issues)

</div>

---

## Overview

**Text should be more than a shape.**

In design models and imported CAD drawings, text often exists as curves or other geometry rather than editable text. It remains visible, yet its information is difficult to reuse or search.

Rhino 3D OCR brings text recognition into Rhino. Recognize Chinese and English text-shaped geometry, review the results, and reconnect the recognized content with its source objects. Save it as object properties, create native Rhino text, or find previously recognized content directly in the viewport.

Built for architects, landscape designers and computational designers who work with geometry and information.

## Showcase

### 01 — Recognize & review · 几何识别

Recognize selected text geometry, review grouped results, and inspect orientation and character correspondence before confirming the output.

![OCR recognition and review in Rhino](Rhino3DOCR/Assets/showcase/ocr-recognition.png)

### 02 — Write back · 信息写回

Keep recognized text attached to its source geometry through object properties. Inspect the recognized content and character-level mapping within Rhino.

![Recognized text and character mapping in Rhino object properties](Rhino3DOCR/Assets/showcase/ocr-writeback.png)

### 03 — Search & locate · 查找定位

Search previously saved OCR text with `OCRFind`, highlight matching geometry, and locate the corresponding objects in the viewport.

![OCRFind search results and highlighted matching geometry](Rhino3DOCR/Assets/showcase/ocr-search.png)

*All three images are based on actual Rhino screenshots, with presentation margins and headings added.*

## Product Demo · 产品演示

**From Geometry to Information.**

See Rhino 3D OCR in action — from recognizing text-shaped geometry to writing back information and locating matching objects.

![Rhino 3D OCR Product Preview](Rhino3DOCR/Assets/demo/Rhino3DOCR-Preview.gif)

[![Watch the Full Demo](Rhino3DOCR/Assets/demo/Rhino3DOCR-Demo-Poster.jpg)](Rhino3DOCR/Assets/demo/Rhino3DOCR-Demo.mp4)

[**Watch Full Demo · 完整演示视频 (MP4)**](Rhino3DOCR/Assets/demo/Rhino3DOCR-Demo.mp4)

## Quick Experience · 快速体验

**From geometry to searchable information — in one Rhino model.**

Start with a dedicated example model and experience the complete OCR workflow before working on your own design files.

[**Download the Quick Experience model (.3dm)**](https://github.com/Sucre0903/Rhino3DOCR/raw/main/examples/Rhino3DOCR-QuickExperience.3dm)

Install Rhino 3D OCR first ([Installation](#installation)), then open the downloaded model in Rhino 8 on Windows.

| Step | Try it in Rhino |
| :--- | :--- |
| **01 — Recognize · 识别** | Run `OCR` and select the intended text geometry in the example. |
| **02 — Review · 核对** | Inspect the recognized text, grouping, orientation and character correspondence. Correct the result if necessary. |
| **03 — Write back · 写回** | Enable property write-back and confirm. Inspect the saved text in the object's properties; optionally try creating native Rhino text. |
| **04 — Find · 查找** | Run `OCRFind`, enter a keyword from the text you have just written back, and locate the matching geometry in the viewport. |

**快速上手：** 安装插件后打开示例模型，依次体验文字识别、结果核对、物件属性写回及关键词查找定位。可进一步尝试生成可编辑的 Rhino 原生文字。

*Tip / 提示：Save a working copy of the model before experimenting, so you can return to the original example at any time. 建议另存副本进行体验，保留原始示例。*

## Features

| Feature | Description |
| :--- | :--- |
| **Geometry recognition** | Recognize selected Chinese and English text-shaped geometry directly in Rhino. |
| **Interactive review** | Inspect groups and orientation, edit recognized text, and review character correspondence. |
| **Structured write-back** | Save OCR results to object properties, including character-level information where mapped. |
| **Native Rhino text** | Create or update editable Rhino text from reviewed results. |
| **Search & navigation** | Search saved OCR text and locate matching objects with `OCRFind`. |
| **Offline inference** | Run OCR locally with the bundled runtime and models, after Rhino's own scripting environment is initialized. |

## Workflow

**Select → Recognize → Review → Write back → Find**

| Command | Purpose |
| :--- | :--- |
| `OCR` | Recognize selected text geometry and review the result before saving. |
| `OCRFind` | Search previously written OCR properties and locate matches. |

Both commands are available from the **3D OCR** toolbar. Existing macros using `RhinoOcr` and `RhinoOcrFind` remain supported.

For searchable source geometry, enable property write-back when confirming the OCR result. Creating native text alone is a separate output option.

## Use cases

- **Imported drawings:** recover readable information from text converted into geometry.
- **Model annotations:** turn selected geometric labels into editable Rhino text or attached object information.
- **Information retrieval:** find previously recognized labels or keywords without manually inspecting the whole model.

Recognition results depend on the input geometry. Review and correct them before using them in downstream design or documentation.

## Installation

**Requirements:** Rhino 8 on Windows x64. Other Rhino versions and macOS have not been validated.

Download the complete Yak package from [GitHub Releases](https://github.com/Sucre0903/Rhino3DOCR/releases/latest). No separate OCR Python installation or model download is required.

### Install or upgrade

1. Download [`rhino3docr-0.8.3-rh8_0-win.yak`](https://github.com/Sucre0903/Rhino3DOCR/releases/tag/v0.8.3) from the release assets.
2. Save your work and close all Rhino windows.
3. Open PowerShell and run:

```powershell
& "$env:ProgramFiles\Rhino 8\System\Yak.exe" install "$env:USERPROFILE\Downloads\rhino3docr-0.8.3-rh8_0-win.yak"
```

4. Restart Rhino and run `OCR` or `OCRFind`.

The example assumes the default Rhino 8 installation path and a Yak file in Downloads. Adjust the paths and filename for your installation or release version.

The same procedure supports upgrading from version 0.8.2. Test on a copy of an important model first. Existing OCR document properties are designed to remain compatible.

> **Download the `.yak` asset, not GitHub's automatically generated Source code ZIP.** The Yak includes the plugin, toolbar, local OCR runtime and three models.

### Quick start

New to the plugin? Start with the [Quick Experience model](#quick-experience--快速体验).

- Run `OCR`, select the text geometry, and review the recognition results.
- Choose property write-back or native Rhino text creation, then confirm.
- Run `OCRFind` to search saved properties and locate matching objects.
- If the **3D OCR** toolbar is hidden, open it from Rhino's Window → Toolbars menu.

### Offline use

OCR inference runs locally. Rhino itself may need to initialize its scripting environment on first use; complete that initialization before working offline.

The current interface and diagnostic messages are primarily in Chinese.

## 中文指南

**几何识文，是一款让 Rhino 中的文字几何重新成为可用信息的离线识别工具。**

在建筑、景观及数字化设计过程中，文字有时会以轮廓曲线等几何形式存在。它们可以被看见，却难以直接编辑、查找和复用。几何识文通过识别、核对、写回和查找，将文字内容与原始几何重新关联。

### 核心能力

| 功能 | 说明 |
| :--- | :--- |
| 文字识别 | 识别选中的中英文文字几何。 |
| 结果核对 | 检查分组、方向及逐字对应关系，编辑识别结果。 |
| 信息写回 | 将识别结果写入物件属性；已建立映射的字符可保留对应信息。 |
| 原生文字 | 将核对后的内容生成或更新为可编辑的 Rhino 文字。 |
| 查找定位 | 搜索已写回文字，并在视口中高亮、定位对应物件。 |
| 离线识别 | Yak 已包含 OCR 运行时及模型，无需单独安装 OCR 环境。 |

### 安装与使用

首次使用推荐下载 [快速体验模型](#quick-experience--快速体验)，按四步指引体验插件核心功能。

1. 从 [Releases](https://github.com/Sucre0903/Rhino3DOCR/releases/latest) 下载 `.yak` 安装包。
2. 关闭 Rhino，按照上方 [安装命令](#install-or-upgrade) 在 PowerShell 中执行安装或升级。
3. 重启 Rhino，通过「3D OCR」工具栏或命令栏输入 `OCR`、`OCRFind`。
4. 使用 `OCR` 识别并核对文字；勾选物件属性写回后，可通过 `OCRFind` 检索对应几何。

**运行环境：** Windows x64、Rhino 8。首次使用可能需要完成 Rhino 自身的脚本环境初始化，之后可断网使用 OCR。

复杂文字的识别结果请先核对再确认写回。既有 0.8.2 用户可使用同一安装方式覆盖升级。

## Support

<details>
<summary>Verification, uninstall and troubleshooting · 校验、卸载与故障排查</summary>

### Verify the download

Compare the downloaded Yak's SHA256 with `SHA256SUMS.txt` attached to the same release.

```powershell
Get-FileHash -Algorithm SHA256 "$env:USERPROFILE\Downloads\rhino3docr-0.8.3-rh8_0-win.yak"
```

### Uninstall

Open `PackageManager` → Installed → `rhino3docr` → Uninstall, then restart Rhino. Saved native text and object properties are expected to remain in the document; verify on a copy if needed.

### Troubleshooting

- **First launch:** complete Rhino's scripting-environment initialization.
- **Diagnostic logs:** press `F2` in Rhino, or run `engine\Check.cmd` in the installed package.
- **Incomplete package details:** local Yak installations may show limited author, description or icon information. If necessary, add the folder containing the Yak to `Rhino.Options.PackageManager.Sources` under Options → Advanced. Separate existing entries with a semicolon, then reopen `PackageManager`. See [custom package sources](https://developer.rhino3d.com/guides/yak/package-sources/).

</details>

For bugs or suggestions, please open a [GitHub Issue](https://github.com/Sucre0903/Rhino3DOCR/issues) with your Rhino and Windows versions, plugin version, reproduction steps and relevant F2 logs. Remove confidential model information and personal paths before sharing.

如遇安装或使用问题，欢迎通过 Issues 反馈，并附上软件版本、复现步骤与脱敏后的 F2 日志。

## Build from source

<details>
<summary>Developer setup and build instructions · 开发与构建</summary>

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

### Release source

The v0.8.3 Yak includes the original source snapshot `Source.zip` (SHA256 `765bfea67e3839463809fa16ed15e29231f4027b2acd66238df8a69b210c2302`). Repository presentation assets, documentation and GitHub configuration were added or updated for publication.

</details>

## License

Original project code is licensed under the [MIT License](LICENSE).

Copyright © 2026 Qin Xu. Third-party libraries, runtimes, OCR models and bundled resources remain subject to their respective licenses and redistribution terms. See [Third-party notices](THIRD-PARTY-NOTICES.md).

See [CHANGELOG.md](CHANGELOG.md) for version history.

---

<div align="center">

**Rhino 3D OCR · 几何识文**

*An independent design tool by [Qin Xu · SUCRE](https://github.com/Sucre0903).*

</div>
