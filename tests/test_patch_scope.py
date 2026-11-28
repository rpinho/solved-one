from pathlib import Path
import sys

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
import patch_check as checker


def source_tree(tmp_path):
    source = tmp_path / "pin"
    source.mkdir()
    checker.git(source, "init", "-q")
    (source / "module.py").write_text("# old\n")
    checker.git(source, "add", "module.py")
    checker.git(source, "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                "commit", "-qm", "trusted pin")
    return source


def test_text_change_is_read_from_index_and_leaves_pin_alone(tmp_path):
    source = source_tree(tmp_path)
    patch = tmp_path / "text.patch"
    patch.write_text("--- a/module.py\n+++ b/module.py\n@@ -1 +1 @@\n-# old\n+# reviewed\n")
    assert checker.patched_files(source, patch, ["module.py"], tmp_path) == {
        "module.py": b"# reviewed\n"}
    assert (source / "module.py").read_bytes() == b"# old\n"
    assert checker.git(source, "status", "--porcelain") == b""


def test_binary_marker_rejected_before_apply(tmp_path):
    source = source_tree(tmp_path)
    patch = tmp_path / "marker.patch"
    patch.write_bytes(b"GIT binary patch\n")
    with pytest.raises(checker.CheckError, match="expected a text patch"):
        checker.patched_files(source, patch, ["module.py"], tmp_path)


@pytest.mark.parametrize("link", ["file", "parent"])
def test_installed_path_must_be_direct(tmp_path, link):
    installed = tmp_path / "installed"
    installed.mkdir()
    source = source_tree(tmp_path)
    if link == "file":
        (installed / "module.py").symlink_to(source / "module.py")
        name = "module.py"
    else:
        (installed / "package").symlink_to(source, target_is_directory=True)
        name = "package/module.py"
    with pytest.raises(checker.CheckError, match="direct path inside the package"):
        checker.install_edit(installed, name, b"# reviewed\n")
    assert (source / "module.py").read_bytes() == b"# old\n"
