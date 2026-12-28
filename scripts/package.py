"""Build the OpenAI plugin ZIP without Git, CI, or maintainer scripts.

The plugin folder holds no images, because Claude's directory refuses text changes
in a plugin that contains them. The logo is added here, to the ZIP only.
"""
import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

repository = Path(__file__).resolve().parents[1]
root = repository / 'plugins/unreasonable-eco'
target = Path(sys.argv[1]).resolve()
if target.is_relative_to(root):
    raise SystemExit('Write the ZIP outside the plugin folder.')
entries = ['plugin.json', 'mcp.json', '.mcp.json', '.codex-plugin',
           '.claude-plugin', 'skills', 'README.md', 'LICENSE']
LOGO = 'assets/eco-icon.png'
LOGO_FIELDS = dict.fromkeys(['composerIcon', 'composerIconDark', 'logo', 'logoDark'], f'./{LOGO}')


def openai_manifest(file, *interface_path):
    """Return the manifest with logo fields; fail if its interface block moved."""
    manifest = json.loads(file.read_text(encoding='utf-8'))
    interface = manifest
    for key in interface_path:
        interface = interface[key]
    interface.update(LOGO_FIELDS)
    return json.dumps(manifest, indent=2, ensure_ascii=False) + '\n'


manifests = {
    'plugin.json': ('extensions', 'com.openai', 'interface'),
    '.codex-plugin/plugin.json': ('interface',),
}


with ZipFile(target, 'w', ZIP_DEFLATED) as archive:
    for entry in entries:
        path = root / entry
        for file in sorted(path.rglob('*')) if path.is_dir() else [path]:
            if file.is_file():
                if file.is_symlink():
                    raise SystemExit(f'Symlink not permitted: {file}')
                name = file.relative_to(root).as_posix()
                member = f'unreasonable-eco/{name}'
                if name in manifests:
                    info = ZipInfo.from_file(file, member)
                    info.compress_type = ZIP_DEFLATED
                    archive.writestr(info, openai_manifest(file, *manifests[name]))
                else:
                    archive.write(file, member)
    archive.write(repository / 'brand/eco-icon-512.png', f'unreasonable-eco/{LOGO}')
print(target)
