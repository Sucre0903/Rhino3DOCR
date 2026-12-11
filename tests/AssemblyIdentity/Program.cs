using System.Reflection.Metadata;
using System.Reflection.Metadata.Ecma335;
using System.Reflection.PortableExecutable;
using System.Runtime.Loader;

if (args.Length != 3)
    throw new ArgumentException("Pass the trial, 0.8.2, and updated RHP paths.");

var paths = args.Select(Path.GetFullPath).ToArray();
var trial = Identity(paths[0]);
var previous = Identity(paths[1]);
var updated = Identity(paths[2]);

if (trial.Guid == updated.Guid || previous.Guid != updated.Guid ||
    previous.Name != updated.Name || trial.Name == updated.Name ||
    previous.Version != new Version(0, 8, 2, 0) || updated.Version != new Version(0, 8, 3, 0))
    throw new InvalidOperationException("Unexpected plug-in identity during upgrade.");

using (var stream = File.OpenRead(paths[2]))
using (var pe = new PEReader(stream))
{
    var metadata = pe.GetMetadataReader();
    CheckCommand(pe, metadata, "RecognizeCommand", "OCR", "Recognize.py");
    CheckCommand(pe, metadata, "FindCommand", "OCRFind", "Find.py");
    CheckCommand(pe, metadata, "LegacyRecognizeCommand", "RhinoOcr", "Recognize.py");
    CheckCommand(pe, metadata, "LegacyFindCommand", "RhinoOcrFind", "Find.py");
}

var context = new AssemblyLoadContext("trial and updated package");
context.LoadFromAssemblyPath(paths[0]);
context.LoadFromAssemblyPath(paths[2]);
Console.WriteLine("Trial and updated package loaded into the same .NET context.");

static void CheckCommand(PEReader pe, MetadataReader metadata, string typeName, string name, string script)
{
    var type = metadata.TypeDefinitions.Select(metadata.GetTypeDefinition)
        .Single(type => metadata.GetString(type.Name) == typeName);
    foreach (var (methodName, literal) in new[] { ("get_EnglishName", name), ("RunCommand", script) })
    {
        var method = type.GetMethods().Select(metadata.GetMethodDefinition)
            .Single(method => metadata.GetString(method.Name) == methodName);
        var il = pe.GetMethodBody(method.RelativeVirtualAddress).GetILReader();
        if (methodName == "RunCommand" && il.ReadByte() != 0x03) // ldarg.1 (doc)
            throw new InvalidDataException("Expected the document argument.");
        if (il.ReadByte() != 0x72 || metadata.GetUserString(MetadataTokens.UserStringHandle(il.ReadInt32() & 0x00ffffff)) != literal)
            throw new InvalidDataException($"Unexpected {typeName}.{methodName} literal.");
    }
    Console.WriteLine($"{name} -> {script}");
}

static (string Name, Guid Guid, Version Version) Identity(string path)
{
    using var stream = File.OpenRead(path);
    using var pe = new PEReader(stream);
    var metadata = pe.GetMetadataReader();
    var assembly = metadata.GetAssemblyDefinition();
    var name = metadata.GetString(assembly.Name);
    foreach (var handle in assembly.GetCustomAttributes())
    {
        var attribute = metadata.GetCustomAttribute(handle);
        if (attribute.Constructor.Kind != HandleKind.MemberReference)
            continue;
        var ctor = metadata.GetMemberReference((MemberReferenceHandle)attribute.Constructor);
        if (ctor.Parent.Kind != HandleKind.TypeReference)
            continue;
        var type = metadata.GetTypeReference((TypeReferenceHandle)ctor.Parent);
        if (metadata.GetString(type.Namespace) != "System.Runtime.InteropServices" ||
            metadata.GetString(type.Name) != "GuidAttribute")
            continue;
        var blob = metadata.GetBlobReader(attribute.Value);
        if (blob.ReadUInt16() != 1)
            throw new InvalidDataException("Invalid GUID attribute header.");
        var guid = Guid.Parse(blob.ReadSerializedString()!);
        Console.WriteLine($"{assembly.Version} {name} {guid}");
        return (name, guid, assembly.Version);
    }
    throw new InvalidDataException($"Assembly {name} is missing its GUID.");
}
