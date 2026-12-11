"""Build the two OCR toolbar icons and native Rhino RUI resource."""

import base64
from io import BytesIO
from pathlib import Path
from uuid import UUID, uuid5
from xml.etree import ElementTree as ET

from PIL import Image, ImageDraw


ASSETS = Path(__file__).resolve().parent / "Rhino3DOCR" / "Assets"
PLUGIN_ID = UUID("9aaef7e3-c428-44d3-9253-8d5fca52cb9a")
TITLE = "3D OCR"
BUTTONS = (
    ("OCR", "RhinoOcr", "Recognize", "识别", "识别选中的文字几何（OCR）"),
    ("OCRFind", "RhinoOcrFind", "Find", "查找", "查找并定位已写回的文字（OCRFind）"),
)


def identifier(name):
    return str(uuid5(PLUGIN_ID, name))


def icon(kind, size):
    base = Image.new("RGBA", (64, 64))
    draw = ImageDraw.Draw(base)
    color = "#17679B" if kind == "Recognize" else "#146D67"
    draw.rounded_rectangle((2, 2, 61, 61), radius=13, fill=color, outline="#0E3443", width=2)
    if kind == "Recognize":
        for x, dx in ((14, 12), (49, -12)):
            for y, dy in ((14, 12), (49, -12)):
                draw.line(((x + dx, y), (x, y), (x, y + dy)), fill="#C6ECFF", width=4)
        draw.line(((22, 43), (32, 21), (42, 43)), fill="#FFFFFF", width=5, joint="curve")
        draw.line((26, 34, 38, 34), fill="#FFFFFF", width=4)
    else:
        draw.ellipse((13, 12, 40, 39), outline="#FFFFFF", width=5)
        draw.line((36, 36, 51, 51), fill="#FFFFFF", width=6)
        draw.line((20, 23, 33, 23), fill="#A7E8DA", width=3)
        draw.line((20, 29, 31, 29), fill="#A7E8DA", width=3)
    return base.resize((size, size), Image.Resampling.LANCZOS)


def label(parent, tag, english, chinese=None):
    element = ET.SubElement(parent, tag)
    ET.SubElement(element, "locale_1033").text = english
    if chinese:
        ET.SubElement(element, "locale_2052").text = chinese


def create_rui():
    root = ET.Element("RhinoUI", major_ver="8", minor_ver="0", guid=str(PLUGIN_ID),
                      plug_in_guid=str(PLUGIN_ID), localize="True", default_language_id="1033")
    extend = ET.SubElement(root, "extend_rhino_menus")
    label(ET.SubElement(extend, "menu", guid=identifier("extend")), "text", "Extend Rhino Menus")
    ET.SubElement(root, "menus")
    group_id = identifier("toolbar group")
    group = ET.SubElement(ET.SubElement(root, "tool_bar_groups"), "tool_bar_group",
                          guid=group_id, dock_bar_guid32=group_id, dock_bar_guid64=group_id,
                          active_tool_bar_group="", single_file="True", hide_single_tab="False",
                          point_floating="0,0")
    label(group, "text", TITLE)
    group_item = ET.SubElement(group, "tool_bar_group_item", guid=identifier("group item"),
                               major_version="1", minor_version="1")
    label(group_item, "text", TITLE)
    toolbar = ET.SubElement(ET.SubElement(root, "tool_bars"), "tool_bar",
                            guid=identifier("toolbar"), item_display_style="control")
    ET.SubElement(group_item, "tool_bar_id").text = toolbar.attrib["guid"]
    label(toolbar, "text", TITLE)
    macros = ET.SubElement(root, "macros")
    for command, previous_command, name, chinese, tooltip in BUTTONS:
        # The original GUID keys keep existing toolbar placements and links valid.
        macro = ET.SubElement(macros, "macro_item", guid=identifier(previous_command), bitmap_id=identifier(name))
        label(macro, "text", command, chinese)
        ET.SubElement(macro, "script").text = "_{}".format(command)
        label(macro, "tooltip", "{} OCR text".format(name), tooltip)
        label(macro, "help_text", "{} OCR text".format(name), tooltip)
        label(macro, "button_text", name, chinese)
        label(macro, "menu_text", name, chinese)
        item = ET.SubElement(toolbar, "tool_bar_item", guid=identifier(previous_command + " button"),
                             button_style="normal")
        ET.SubElement(item, "left_macro_id").text = macro.attrib["guid"]
        ET.SubElement(item, "right_macro_id").text = str(UUID(int=0))
    bitmaps = ET.SubElement(root, "bitmaps")
    for tag, size in (("small_bitmap", 16), ("normal_bitmap", 24), ("large_bitmap", 32)):
        strip = Image.new("RGBA", (size * len(BUTTONS), size))
        family = ET.SubElement(bitmaps, tag, item_width=str(size), item_height=str(size))
        bitmap = ET.SubElement(family, "bitmap")
        for index, (_, _, name, _, _) in enumerate(BUTTONS):
            ET.SubElement(family, "bitmap_item", guid=identifier(name), index=str(index))
            strip.paste(icon(name, size), (index * size, 0))
        with BytesIO() as data:
            strip.save(data, format="PNG")
            bitmap.text = base64.b64encode(data.getvalue()).decode("ascii")
    ET.SubElement(root, "scripts")
    ET.indent(root)
    ET.ElementTree(root).write(ASSETS / "Rhino3DOCRYak.rui", encoding="utf-8", xml_declaration=True)
    icon("Recognize", 64).save(ASSETS / "Rhino3DOCR.ico", sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64)])


if __name__ == "__main__":
    create_rui()
