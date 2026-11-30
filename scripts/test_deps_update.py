#!/usr/bin/env python3
"""Self-check for the parts of deps_update.py that need no network and no SDK."""

import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import deps_update as d  # noqa: E402

assert d.vtuple("3.51.0-0.3.pre") == (3, 51, 0, 0, 3)
assert d.vtuple("v1.12.0") > d.vtuple("v1.9.3")

# Only release tags count, and nothing that git could read as an option.
assert d.VERSION_TAG.match("v0.4.0") and d.VERSION_TAG.match("1.2")
for tag in ("v1.0.0-rc.1", "--upload-pack=x", "latest", "v1.0.0+build"):
    assert not d.VERSION_TAG.match(tag), tag

with tempfile.TemporaryDirectory() as tmp:
    project = Path(tmp) / "app"
    project.mkdir()
    (project / "pubspec.yaml").write_text(
        "name: app\nenvironment:\n  sdk: ^3.13.0\n  flutter: '>=3.50.0 <4.0.0'\ndependencies:\n  flutter:\n    sdk: flutter\n"
    )
    assert d.env_floor(project, "sdk") == "3.13.0"
    assert d.env_floor(project, "flutter") == "3.50.0"
    assert d.is_flutter(project)

    # A url that is not https / ssh / git is listed but never handed to git.
    (project / "pubspec.lock").write_text(
        "packages:\n"
        "  hosted_pkg:\n    dependency: direct main\n    source: hosted\n    version: \"1.0.0\"\n"
        "  own_kit:\n    dependency: direct main\n    description:\n      path: \".\"\n"
        "      ref: \"v0.4.0\"\n      resolved-ref: abc123\n      url: \"--upload-pack=evil\"\n"
        "    source: git\n    version: \"0.4.0\"\n"
        "sdks:\n  dart: \">=3.13.0 <4.0.0\"\n"
    )
    deps = d.git_deps(project)
    assert [(g.name, g.ref, g.url, g.latest) for g in deps] == [("own_kit", "v0.4.0", "--upload-pack=evil", "")], deps

    roots = [d.Root("pub", ".", blocked=[d.Item("mobile_scanner", "6.0.0", "7.0.0", "direct", ["Because own_kit depends on mobile_scanner ^6.0.0"])])]
    d.mark_own_holders(roots, deps)
    assert "held by own package own_kit" in roots[0].blocked[0].reason[-1]

print("deps_update self-check: OK")
