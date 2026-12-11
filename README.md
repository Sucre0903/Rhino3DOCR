# Rhino 3D OCR

Offline Chinese and English text geometry recognition and search for Rhino 8 on Windows.

Rhino 3D OCR recognizes text-shaped geometry in a Rhino model, lets you review the result, and writes recognized text back to object properties or creates editable native Rhino text. Search previously written text and locate matches in the viewport.

**Rhino 8 · Windows x64 · Offline OCR**

Interface and diagnostic messages are primarily in Chinese.

[Download v0.8.3](https://github.com/Sucre0903/Rhino3DOCR/releases/tag/v0.8.3) · [Report an issue](https://github.com/Sucre0903/Rhino3DOCR/issues)

## Features

- `OCR`: select text geometry, recognize and review groups, orientation and character correspondence, then write results back or create editable text.
- `OCRFind`: search existing OCR properties and highlight/locate matches in the viewport.
- **3D OCR** toolbar with recognition and search buttons.
- Legacy macros `RhinoOcr` and `RhinoOcrFind` remain available.
- Bundled OCR runtime and three models; OCR inference works offline after Rhino's own scripting environment has initialized.

## Requirements and installation

Windows x64 with Rhino 8. Rhino 7, Rhino 9 and macOS are not validated. No separate OCR Python installation is required.

1. Download `rhino3docr-0.8.3-rh8_0-win.yak` from [GitHub Releases](https://github.com/Sucre0903/Rhino3DOCR/releases). Do not use GitHub's automatically generated source archives as installers.
2. Save your models and close all Rhino windows.
3. Open PowerShell. With Rhino in the default location and the Yak in Downloads, run:

```powershell
& "$env:ProgramFiles\Rhino 8\System\Yak.exe" install "$env:USERPROFILE\Downloads\rhino3docr-0.8.3-rh8_0-win.yak"
```

Change the paths if your files are elsewhere. Restart Rhino after a successful install. Use `PackageManager` to check the installed package `rhino3docr`, and press F2 after starting `OCR` to check the plugin version and logs.

For an upgrade from 0.8.2, use the same procedure without uninstalling first. Test on a copy of your model. Existing OCR document properties are designed to remain compatible.

Optional download integrity check (compare with `SHA256SUMS.txt` from the same release):

```powershell
Get-FileHash -Algorithm SHA256 "$env:USERPROFILE\Downloads\rhino3docr-0.8.3-rh8_0-win.yak"
```

## Quick start

1. Select text geometry with `OCR`, review the recognition result, then choose property writeback or native text creation.
2. Run `OCRFind` to search written-back text and locate matches.
3. Alternatively, use the **3D OCR** toolbar. If hidden, use Rhino's Window → Toolbars menu.

### Troubleshooting and uninstall

- Rhino may initialize its own scripting environment on first use. Complete this before attempting an offline session.
- Local Yak installations may show incomplete package details. If needed, append the full directory containing the Yak to `Rhino.Options.PackageManager.Sources` in Options → Advanced, separated from existing sources by a semicolon. Reopen `PackageManager`. See [custom package sources](https://developer.rhino3d.com/guides/yak/package-sources/).
- Press F2 for logs; `engine\Check.cmd` in the installed package checks the bundled runtime.
- Uninstall `rhino3docr` from the Installed tab of `PackageManager`, then restart Rhino. Saved native text and object properties are expected to remain in the document; verify on a copy if needed.
- Report reproducible issues via [GitHub Issues](https://github.com/Sucre0903/Rhino3DOCR/issues). Include Rhino, Windows and plugin versions, install method, steps, expected and actual results, and relevant F2 logs. Remove personal paths and confidential project information from logs and sample files.

## Build from source

The repository retains the original plugin layout and the exact `OCR-0.7.4-Update.zip` engine baseline. Reference toolchain: .NET SDK 8.0.428, RhinoCommon 8.0.23304.9001, `net48`, Python 3.12, Pillow and Yak CLI 0.15.1.

Use a clean exported copy of the target commit (not a Git working directory) for packaging. The v0.8.3 source packer recursively copies files and does not exclude `.git` or all local artifacts.

```powershell
dotnet build Rhino3DOCR/Rhino3DOCR.csproj -c Release
python -m pip install Pillow
python -m unittest discover -s tests
```

For the v0.8.3 entry-point update, a verified 0.8.2 Yak can supply the unchanged engine. Put all inputs and the new staging directory outside the source export.

```powershell
python build_yak.py --baseline OCR-0.7.4-Update.zip --plugin-bin Rhino3DOCR/bin/Release/net48 --previous-yak "PATH_TO_0.8.2_YAK" --yak "PATH_TO_YAK" --stage "NEW_PACKAGE_DIRECTORY"
```

The 0.8.2 Yak is a separate historical input, not included in this repository. Its expected SHA256 is `0c3f7701ba1bfff708db8d364054b69da140c1b5cbfc0099e566fc4814850c41`.

For a full dependency build, obtain the archives and Windows wheels described in the baseline's `requirements-win64.txt`, `portable-manifest.json` and `setup_ocr.py`:

```powershell
python build_yak.py --baseline OCR-0.7.4-Update.zip --plugin-bin Rhino3DOCR/bin/Release/net48 --python-archive "PATH_TO_CPYTHON_TAR" --wheelhouse "PATH_TO_WHEELS" --model-archives "PATH_TO_MODEL_TARS" --yak "PATH_TO_YAK" --stage "NEW_PACKAGE_DIRECTORY"
```

The baseline SHA256 is `948e13a9173f882393e491a5b0b7096d3fb40b44b196a1fd93d1216058d74d1c`. Ordinary wheel hashes are not fully pinned, so a new build is not guaranteed byte-identical to the existing Yak and must be independently tested and hashed.

`tests/AssemblyIdentity` is a historical upgrade check requiring the 0.8.0, 0.8.2 and 0.8.3 RHP inputs. The Python entry and toolbar tests do not substitute for real Rhino acceptance.

## 中文快速指南

Rhino 3D OCR 是面向 Windows Rhino 8 的离线中英文文字几何识别和查找工具。下载 Release 中的 `.yak`，关闭 Rhino，按上方 PowerShell 命令安装或覆盖升级。重启后输入 `OCR`、`OCRFind` 或使用「3D OCR」工具栏。首次使用如遇 Rhino 脚本环境初始化，请先完成初始化再断网测试。卸载通过 `PackageManager` 完成。报错请提供 F2 日志及脱敏的最小复现模型。

## Release source

The v0.8.3 Yak contains the original source snapshot (`Source.zip`, SHA-256 `765bfea67e3839463809fa16ed15e29231f4027b2acd66238df8a69b210c2302`). Repository documentation and GitHub configuration have been added or updated for publication; the other original source files are unchanged. Build future releases from a clean exported commit, not a Git working tree.

## License

Original project code is licensed under the [MIT License](LICENSE), copyright © 2026 Qin Xu. Third-party components, runtimes, models and resources remain subject to their respective terms. See [Third-party notices](THIRD-PARTY-NOTICES.md).
