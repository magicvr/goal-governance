"""Exercise project-owned issue data through the existing distribution surfaces."""
from __future__ import annotations

import json
from pathlib import Path
import re
import shutil
import tempfile
import unittest
from unittest import mock
import zipfile

from docs.tests.test_workspace_protocol import parse_frontmatter
from mcp import config, lifecycle
from scripts import pack_core_release, stage_skills_mirrors
from scripts.tests.test_skills_update import REPO_ROOT, SKILLS, _args, pack, update


class IssueStorageTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix="gg-issues-")
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def test_project_data_excluded_from_stage_and_both_archives(self):
        package = self.root / "skills"
        shutil.copytree(SKILLS, package)
        issue = Path("docs/issues/2026-12/private/notes.bin")
        for location in (self.root, package, package / "core"):
            path = location / issue
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(b"project-only")
        sources = [source for source, _ in stage_skills_mirrors.planned_pairs(self.root)]
        self.assertNotIn(self.root / issue, sources)
        self.assertFalse((SKILLS / "core/docs/issues").exists())
        options = dict(version="0.0.0-issues", output_dir=self.root, skills_root=package, skip_stage=True)
        skills = pack.pack_skills(**options)
        core = pack_core_release.pack_core(**options)
        for result in (skills, core):
            with zipfile.ZipFile(result.zip_path) as archive:
                self.assertFalse(any("/docs/issues/" in n for n in archive.namelist()))
                guide = next(n for n in archive.namelist() if n.endswith("/architecture/governance-guide.md"))
                self.assertIn(b"issue_refs", archive.read(guide))

    def test_published_path_expression_and_examples(self):
        guide = (REPO_ROOT / "docs/architecture/governance-guide.md").read_text(encoding="utf-8")
        section = guide.split('id="issue-refs"', 1)[1].split("## 5.", 1)[0]
        pattern = re.compile(section.split("```text\n", 1)[1].split("\n", 1)[0])
        examples = re.findall(r"`issue_refs: ([^`]+)`", section)
        self.assertEqual(len(examples), 3)
        first, second, both = examples
        self.assertEqual([item.strip() for item in both.split(",")], [first, second])
        for path in (first, second, "issues/2000-01/a1-b/issue.md"):
            self.assertIsNotNone(pattern.fullmatch(path))
        for invalid in ("", "[]", first + ",", first + "#heading", "../" + first,
                        "docs/" + first, "/" + first, "https://example.org/" + first,
                        first.replace("2026-12", "0000-01"), first.replace("12/", "13/"),
                        first.replace("12/", "00/"), first.replace("draft", "Draft"),
                        first.replace("draft", ".."), first.replace("draft", "draft/.."),
                        first.replace("draft-", "draft--"), first.replace("/", "\\")):
            self.assertIsNone(pattern.fullmatch(invalid), invalid)

    def test_consumer_owns_issues_across_install_upgrade_rollback_and_mcp(self):
        archive = pack.pack_skills(version="0.0.0-issues", output_dir=self.root, skip_stage=True)
        for name in ("docs", "governance"):
            with self.subTest(root=name):
                target = self.root / name
                package = target / "skills"
                shutil.copytree(SKILLS, package)
                if name != "docs":
                    (target / ".goal-governance.json").write_text(
                        json.dumps({"governance_root": name}), encoding="utf-8")
                root = config.governance_root_dir(target)
                self.assertEqual(root, target.resolve() / name)
                update.run_installer(package, target, methodology_dir=name)
                self.assertFalse((root / "issues").exists())
                guide = (root / "architecture/governance-guide.md").read_text(encoding="utf-8")
                self.assertIn(name + "/issues/YYYY-MM/", guide)
                first, second, both = re.findall(r"`issue_refs: ([^`]+)`", guide)
                goal = root / "workspaces/workspace-001-demo/GOAL-001-demo/00-meta.md"
                goal.parent.mkdir(parents=True)
                header = "---\nstatus: active\ncreated: 2026-12-18\nupdated: 2026-12-18\nparent: null\nversion: 1.0.0\n"
                for refs in (None, first, both):
                    goal.write_text(header + "id: GOAL-001-demo\ntitle: Demo\n" +
                                    (f"issue_refs: {refs}\n" if refs else "") + "---\n", encoding="utf-8")
                    self.assertEqual(parse_frontmatter(goal).get("issue_refs"), refs)
                a, b = root / first, root / second
                a.parent.mkdir(parents=True)
                b.parent.mkdir(parents=True)
                a.write_bytes((header + f"issue_refs: {second}\nteam: [one, two]\n---\n# A\n").replace("\n", "\r\n").encode())
                b.write_text(header + "---\n# B\n", encoding="utf-8")
                note = b.parent / "team/notes.bin"
                note.parent.mkdir()
                note.write_bytes(b"\x00\xff\r\n")
                self.assertEqual(root / parse_frontmatter(a)["issue_refs"], b)
                self.assertNotIn("issue_refs", parse_frontmatter(b))
                expected = {p: p.read_bytes() for p in (goal, a, b, note)}
                def check():
                    self.assertEqual({p: p.read_bytes() for p in expected}, expected)
                    self.assertEqual({p for p in (root / "issues").rglob("*") if p.is_file()}, {a, b, note})
                update.run_installer(package, target, methodology_dir=name)
                check()
                args = _args(target, archive, methodology_dir=name, skip_install=False)
                report = update.update_package(args)
                self.assertEqual(report["result"], "updated")
                self.assertEqual(report["current_protocol"], "0.1.0")
                self.assertEqual(report["current_protocol"], report["incoming_protocol"])
                check()
                # Distinct archive version also separates same-second rollback directories.
                other = pack.pack_skills(version="0.0.0-fail", output_dir=self.root, skip_stage=True)
                marker = package / "old.txt"
                marker.write_bytes(b"before")
                with mock.patch.object(update, "run_installer", side_effect=update.UpdateError("injected")):
                    with self.assertRaisesRegex(update.UpdateError, "injected"):
                        update.update_package(_args(target, other, methodology_dir=name, skip_install=False))
                self.assertEqual(marker.read_bytes(), b"before")
                check()
                lifecycle.install(target, confirm=True, version="1.0.0")
                lifecycle.upgrade(target, confirm=True, version="1.0.1")
                lifecycle.uninstall(target, confirm=True)
                check()
