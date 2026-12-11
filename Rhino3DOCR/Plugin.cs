using System;
using System.IO;
using System.Runtime.InteropServices;
using Rhino;
using Rhino.Commands;
using Rhino.PlugIns;

[assembly: Guid("9aaef7e3-c428-44d3-9253-8d5fca52cb9a")]
[assembly: PlugInDescription(DescriptionType.Organization, "Rhino 3D OCR")]
[assembly: PlugInDescription(DescriptionType.Icon, "Rhino3DOCR.ico")]

namespace Rhino3DOCR
{
    public sealed class OcrPlugin : PlugIn
    {
        protected override string LocalPlugInName => "Rhino 3D OCR";
        public override PlugInLoadTime LoadTime => PlugInLoadTime.AtStartup;

        internal static Result Run(RhinoDoc doc, string scriptName)
        {
            var assemblyFolder = Path.GetDirectoryName(typeof(OcrPlugin).Assembly.Location);
            if (string.IsNullOrEmpty(assemblyFolder))
            {
                RhinoApp.WriteLine("[Rhino 3D OCR] 无法取得插件目录。请重新安装本地 .yak，再启动 Rhino。");
                return Result.Failure;
            }

            var script = Path.Combine(assemblyFolder, scriptName);
            if (!File.Exists(script))
            {
                RhinoApp.WriteLine("[Rhino 3D OCR] 缺少 {0}。请重新安装本地 .yak。", script);
                return Result.Failure;
            }

            try
            {
                var started = RhinoApp.RunScript(doc.RuntimeSerialNumber, "_-ScriptEditor _R \"" + script + "\"", false);
                if (started)
                    return Result.Success;

                RhinoApp.WriteLine("[Rhino 3D OCR] Rhino 未能启动脚本。请按 F2 查看命令历史。");
            }
            catch (ApplicationException ex)
            {
                RhinoApp.WriteLine("[Rhino 3D OCR] 启动失败。请结束当前命令再重试。{0}", ex.Message);
            }
            return Result.Failure;
        }
    }

    [CommandStyle(Style.ScriptRunner | Style.DoNotRepeat)]
    [Guid("29ea3119-d65b-4c67-bdbc-c65ba8f70143")]
    public sealed class RecognizeCommand : Command
    {
        public override string EnglishName => "OCR";

        protected override Result RunCommand(RhinoDoc doc, RunMode mode)
        {
            return OcrPlugin.Run(doc, "Recognize.py");
        }
    }

    [CommandStyle(Style.ScriptRunner | Style.DoNotRepeat)]
    [Guid("56f2e6d4-33e0-419b-9eb5-b0a9a694ac82")]
    public sealed class FindCommand : Command
    {
        public override string EnglishName => "OCRFind";

        protected override Result RunCommand(RhinoDoc doc, RunMode mode)
        {
            return OcrPlugin.Run(doc, "Find.py");
        }
    }

    [CommandStyle(Style.Hidden | Style.ScriptRunner | Style.DoNotRepeat)]
    [Guid("97ac98f7-4b9c-406d-9a99-f8c0e7572e60")]
    public sealed class LegacyRecognizeCommand : Command
    {
        public override string EnglishName => "RhinoOcr";

        protected override Result RunCommand(RhinoDoc doc, RunMode mode)
        {
            return OcrPlugin.Run(doc, "Recognize.py");
        }
    }

    [CommandStyle(Style.Hidden | Style.ScriptRunner | Style.DoNotRepeat)]
    [Guid("2f7302f8-3248-4621-8f58-cf6177ecf3b6")]
    public sealed class LegacyFindCommand : Command
    {
        public override string EnglishName => "RhinoOcrFind";

        protected override Result RunCommand(RhinoDoc doc, RunMode mode)
        {
            return OcrPlugin.Run(doc, "Find.py");
        }
    }
}
