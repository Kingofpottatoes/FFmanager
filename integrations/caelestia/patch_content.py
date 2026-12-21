"""
insert or remove ffmanager blocks in caelestia dashboard Component.qml

usage:
    patch_content.py install   CONTENT_QML
    patch_content.py uninstall CONTENT_QML

The blocks are wrapped in marker comments, so installing twice does nothing
and uninstalling removes exactly what was added.
"""
import shutil
import sys
from pathlib import Path

START_MARKER= ">>> firefox manager"
END_MARKER="<<< firefox manager"

SNIPPETS_DIR=Path(__file__).resolve().parent/"snippets"
TAB_SNIPPET=SNIPPETS_DIR/"tab_entry.qml"
COMPONENT_SNIPPET = SNIPPETS_DIR/"component.qml"

COMPONENT_ANCHOR= "required property FileDialog facePicker"
TAB_ANCHOR = "component: performanceComponent"

def find_line(lines,text):
    for i,line in enumerate(lines):
        if text in line:
            return i
    return None

def read_snippets(path):
    text=path.read_text(encoding="utf-8")
    if not text.endswith("\n"):
        text+="\n"
    return text.splitlines(keepends=True)

def install(content_path):
    lines = content_path.read_text(encoding="utf-8").splitlines(keepends=True)
    if find_line(lines,START_MARKER) is not None:
        print("FFmanager blocks already present, nothing to do")
        return 0
    component_index=find_line(lines,COMPONENT_ANCHOR)
    tab_index=find_line(lines,TAB_ANCHOR)
    if component_index is None or tab_index is None:
        print("Could not find where to insert the FFmanager tab in "
              f"{content_path}: Caelestia's layout probably changed. "
              "Nothing was modified.", file=sys.stderr)
        return 1
    tab_insert_at=tab_index-1
    if lines[tab_insert_at].strip() != "{":
        print(f"Unexpected layout around line {tab_index + 1} of {content_path}. "
              "Nothing was modified.", file=sys.stderr)
        return 1
    component_insert_at=component_index+1
    shutil.copy2(content_path,content_path.with_name(content_path.name + ".bak"))
    insertions=sorted([(tab_insert_at,read_snippets(TAB_SNIPPET)),(component_insert_at,read_snippets(COMPONENT_SNIPPET))], key=lambda item: item[0],reverse=True)
    for index,snippet in insertions:
        lines[index:index]=snippet
    content_path.write_text("".join(lines), encoding="utf-8")
    print(f"FFmanager blocks added to {content_path}")
    return 0

def uninstall(content_path):
    lines = content_path.read_text(encoding="utf-8").splitlines(keepends=True)
    kept= []
    inside_block = False
    removed = 0
    for line in lines:
        if START_MARKER in line:
            inside_block=True
        if inside_block:
            removed+=1
            if END_MARKER in line:
                inside_block=False
            continue
        kept.append(line)
    if inside_block:
        print(f"Unclosed FFmanager block in {content_path}. Nothing was modified.",
              file=sys.stderr)
        return 1
    if removed == 0:
        print("No FFmanager blocks found, nothing to do")
        return 0
    content_path.write_text("".join(kept), encoding="utf-8")
    print(f"FFmanager blocks removed from {content_path}")
    return 0

def main():
    if len(sys.argv) != 3 or sys.argv[1] not in ("install", "uninstall"):
        print(__doc__, file=sys.stderr)
        return 2
    content_path = Path(sys.argv[2])
    if not content_path.is_file():
        print(f"{content_path} not found", file=sys.stderr)
        return 1
    if sys.argv[1] == "install":
        return install(content_path)
    return uninstall(content_path)
if __name__ == "__main__":
    sys.exit(main())