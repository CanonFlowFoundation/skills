from __future__ import annotations
import importlib.util
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import collection


class CollectionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.base = Path(self.temp.name)
        self.addCleanup(self.temp.cleanup)
        self.source = self.base / "repo"
        self.source.mkdir()
        for name, category in [("alpha", "languages/fsharp"), ("beta", "data/retrieval")]:
            folder = self.source / "skills" / category / name
            (folder / "references").mkdir(parents=True)
            (folder / "SKILL.md").write_text(f'---\nname: {name}\ndescription: "Exercise {name}"\n---\n\nRead [details](references/case.md).\n')
            (folder / "references/case.md").write_text("A concrete decision.\n")
        self.rows = [dict(name=n, category=c, path=f"skills/{c}/{n}", description=f"Exercise {n}")
                     for n, c in [("alpha", "languages/fsharp"), ("beta", "data/retrieval")]]
        self.write_catalog()
        self.destination = self.base / "installed"

    def write_catalog(self):
        (self.source / "catalog.json").write_text(json.dumps({"schemaVersion": 1, "skills": self.rows}))

    def test_real_collection_covers_all_skills(self):
        rows = collection.validate(ROOT)
        self.assertEqual(len(rows), 65)
        self.assertEqual(len({row["name"] for row in rows}), 65)

    def test_all_real_skills_install_with_identical_resources(self):
        rows = collection.validate(ROOT)
        collection.install(ROOT, rows, self.destination)
        self.assertEqual(len(list(self.destination.iterdir())), 65)
        for row in rows:
            source = ROOT / row["path"]
            for file in source.rglob("*"):
                if file.is_file() and "__pycache__" not in file.parts and file.suffix != ".pyc":
                    installed = self.destination / row["name"] / file.relative_to(source)
                    self.assertEqual(hashlib.sha256(file.read_bytes()).digest(), hashlib.sha256(installed.read_bytes()).digest())

    def test_nested_selection_installs_flat_with_working_references(self):
        rows = collection.validate(self.source)
        chosen = collection.select(rows, [], ["languages"], False)
        collection.install(self.source, chosen, self.destination)
        self.assertEqual({p.name for p in self.destination.iterdir()}, {"alpha"})
        self.assertEqual((self.destination / "alpha/references/case.md").read_text(), "A concrete decision.\n")

    def test_dry_run_does_not_create_destination(self):
        targets = collection.install(self.source, self.rows, self.destination, True)
        self.assertEqual(len(targets), 2)
        self.assertFalse(self.destination.exists())

    def test_collision_leaves_existing_and_other_selected_skills_untouched(self):
        (self.destination / "beta").mkdir(parents=True)
        (self.destination / "beta/user.txt").write_text("keep")
        with self.assertRaisesRegex(ValueError, "overwrite"):
            collection.install(self.source, self.rows, self.destination)
        self.assertFalse((self.destination / "alpha").exists())
        self.assertEqual((self.destination / "beta/user.txt").read_text(), "keep")

    def test_unknown_skill_or_category_refuses_selection(self):
        for names, cats in [(["missing"], []), ([], ["languages/fsh"]), ([], [])]:
            with self.assertRaises(ValueError):
                collection.select(self.rows, names, cats, False)

    def test_catalog_cannot_route_outside_repository(self):
        self.rows[0]["path"] = "../outside"
        self.write_catalog()
        with self.assertRaises(ValueError):
            collection.validate(self.source)

    def test_unlisted_skill_is_not_silently_omitted(self):
        extra = self.source / "skills/data/extra/SKILL.md"
        extra.parent.mkdir(parents=True)
        extra.write_text("unlisted")
        with self.assertRaisesRegex(ValueError, "coverage"):
            collection.validate(self.source)

    def test_broken_reference_is_rejected(self):
        (self.source / self.rows[0]["path"] / "references/case.md").unlink()
        with self.assertRaisesRegex(ValueError, "broken local link"):
            collection.validate(self.source)

    def test_cross_skill_link_is_rejected_before_flat_install(self):
        file = self.source / self.rows[0]["path"] / "SKILL.md"
        file.write_text(file.read_text() + "[cross](../../../data/retrieval/beta/SKILL.md)\n")
        with self.assertRaisesRegex(ValueError, "flat install"):
            collection.validate(self.source)

    def test_source_resource_symlink_is_rejected(self):
        (self.source / self.rows[0]["path"] / "linked").symlink_to(self.base)
        with self.assertRaisesRegex(ValueError, "unsupported resource"):
            collection.validate(self.source)

    def test_destination_symlink_is_rejected(self):
        real = self.base / "real"
        real.mkdir()
        self.destination.symlink_to(real)
        with self.assertRaisesRegex(ValueError, "symlink"):
            collection.install(self.source, self.rows, self.destination)
        self.assertEqual(list(real.iterdir()), [])

    def test_destination_cannot_overlap_source(self):
        for target in (self.source / "installed", self.base):
            with self.assertRaisesRegex(ValueError, "outside"):
                collection.install(self.source, self.rows, target)

    def test_copy_failure_publishes_no_partial_skills(self):
        real_copy = collection.shutil.copytree
        count = 0
        def fail_copy(*args, **kwargs):
            nonlocal count
            # The public call uses only two positional arguments; recursive
            # copytree calls carry additional positional arguments.
            if len(args) == 2:
                count += 1
                if count == 2:
                    raise OSError("simulated full disk")
            return real_copy(*args, **kwargs)
        with patch.object(collection.shutil, "copytree", side_effect=fail_copy):
            with self.assertRaisesRegex(OSError, "full disk"):
                collection.install(self.source, self.rows, self.destination)
        self.assertEqual(list(self.destination.iterdir()), [])

    def test_publish_failure_rolls_back_already_published_skill(self):
        original = Path.rename
        count = 0
        def rename(path, target):
            nonlocal count
            count += 1
            if count == 2:
                raise OSError("simulated rename failure")
            return original(path, target)
        with patch.object(Path, "rename", rename):
            with self.assertRaisesRegex(OSError, "rename failure"):
                collection.install(self.source, self.rows, self.destination)
        self.assertEqual(list(self.destination.iterdir()), [])

    def test_cli_list_and_invalid_selection(self):
        script = ROOT / "scripts/collection.py"
        listing = subprocess.run([sys.executable, str(script), "list", "--category", "data/retrieval", "--json"], capture_output=True, text=True)
        self.assertEqual(listing.returncode, 0, listing.stderr)
        self.assertIn("retrieval-evaluation", {row["name"] for row in json.loads(listing.stdout)})
        bad = subprocess.run([sys.executable, str(script), "install", "--skill", "absent", "--dest", str(self.destination)], capture_output=True, text=True)
        self.assertNotEqual(bad.returncode, 0)
        self.assertFalse(self.destination.exists())


class CardTests(unittest.TestCase):
    def test_card_build_is_offline_and_catalogue_text_cannot_end_script(self):
        script = ROOT / "skills/languages/fsharp/fsharp-working-set/scripts/build_card.py"
        spec = importlib.util.spec_from_file_location("build_card", script)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            catalog = base / "catalogue.json"
            attack = '</script><script>throw new Error("injected")</script>'
            catalog.write_text(json.dumps({"categories": [{"cat": attack, "anchor": "test", "items": [{"name": attack, "id": attack, "sig": "test", "use": "test", "kind": "pattern"}]}]}))
            out = module.build(catalog, module.DEFAULT_TEMPLATE, base / "card.html")
            html = out.read_text()
            self.assertNotIn(attack, html)
            self.assertNotIn("fonts.googleapis.com", html)
            self.assertIn("\\u003c/script", html)

    def test_template_marker_must_be_unique(self):
        script = ROOT / "skills/languages/fsharp/fsharp-working-set/scripts/build_card.py"
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            template = base / "bad.html"
            template.write_text("__CATALOGUE__ __CATALOGUE__")
            proc = subprocess.run([sys.executable, str(script), str(base / "out.html"), "--template", str(template)], capture_output=True, text=True)
            self.assertNotEqual(proc.returncode, 0)
            self.assertFalse((base / "out.html").exists())


if __name__ == "__main__":
    unittest.main()
