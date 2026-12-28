"""Build the OpenAI plugin ZIP without Git, CI, or maintainer scripts.

The plugin folder holds no images, because Claude's directory refuses text changes
in a plugin that contains them. The logo is added here, to the ZIP only.
"""
import json
import sys
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

repository = Path(__file__).resolve().parents[1]
root = repository / 'plugins/unreasonable-eco'
target = Path(sys.argv[1]).resolve()
if target.is_relative_to(root):
    raise SystemExit('Write the ZIP outside the plugin folder.')
entries = ['plugin.json', 'mcp.json', '.mcp.json', '.codex-plugin',
           '.claude-plugin', 'skills', 'README.md', 'LICENSE']
LOGO = 'assets/eco-icon.png'
LOGO_FIELDS = dict.fromkeys(['composerIcon', 'composerIconDark', 'logo', 'logoDark'], f'./{LOGO}')


def with_logo(name, text):
    """Add the logo fields to an OpenAI manifest; return other files unchanged."""
    if name not in {'plugin.json', '.codex-plugin/plugin.json'}:
        return text
    manifest = json.loads(text)
    manifest['extensions']['com.openai'].get('interface', {}).update(LOGO_FIELDS)
    manifest.get('interface', {}).update(LOGO_FIELDS)
    return json.dumps(manifest, indent=2, ensure_ascii=False) + '\n'


with ZipFile(target, 'w', ZIP_DEFLATED) as archive:
    for entry in entries:
        path = root / entry
        for file in sorted(path.rglob('*')) if path.is_dir() else [path]:
            if file.is_file():
                if file.is_symlink():
                    raise SystemExit(f'Symlink not permitted: {file}')
                name = file.relative_to(root).as_posix()
                archive.writestr(f'unreasonable-eco/{name}', with_logo(name, file.read_text()))
    archive.write(repository / 'brand/eco-icon-512.png', f'unreasonable-eco/{LOGO}')
print(target)
