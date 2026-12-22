"""Exercise the installed packet checker on synthetic inputs without any model or service."""
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import collection


def write_json(path, value):
    raw = json.dumps(value, sort_keys=True).encode()
    path.write_bytes(raw)
    return sha256(raw).hexdigest()


class PacketTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        dest = tempfile.TemporaryDirectory()
        cls.addClassCleanup(dest.cleanup)
        rows = collection.select(collection.validate(ROOT), ["cf-freehand"], [], False)
        collection.install(ROOT, rows, Path(dest.name))
        cls.helper = Path(dest.name) / "cf-freehand/scripts/check_packet.py"

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name).resolve() / "try01"
        self.folder = self.root / "input"
        self.receipt = self.folder / "evidence" / "verdict.txt"
        self.receipt.parent.mkdir(parents=True)
        self.receipt.write_text("Fail")
        (self.folder / "source").mkdir()
        (self.folder / "source/a").write_text("private fixture")
        (self.folder / "HANDOFF.md").write_text("Inspect a previous failure.")
        self.commit = "a" * 40
        self.repos = {"example": dict(commit=self.commit, tree="b" * 40, parent="c" * 40, base="d" * 40)}
        write_json(self.folder / "subject.json", self.repos)
        write_json(self.folder / "author-manifest.json", {"verdict.txt": sha256(b"Fail").hexdigest()})
        self.prompt = self.root / "prompt.txt"
        self.prompt.write_text("Independent check")
        self.packet = {"repositories": self.repos}
        self.freeze()

    def freeze(self):
        files = {f.relative_to(self.folder).as_posix(): sha256(f.read_bytes()).hexdigest()
                 for f in self.folder.rglob("*") if f.is_file()}
        prompt_hash = sha256(self.prompt.read_bytes()).hexdigest()
        self.packet.update(input_sha256=files, prompt_sha256=prompt_hash,
                           author_manifest_sha256=files["author-manifest.json"])
        self.pin = write_json(self.root / "packet.json", self.packet)
        write_json(self.root / "frozen.json", dict(packet_sha256=self.pin, prompt_sha256=prompt_hash))

    def check(self, expected_exit=2):
        result = subprocess.run([sys.executable, "-I", "-B", self.helper, self.root, self.pin, self.commit],
                                cwd=self.root.parent, capture_output=True, text=True, timeout=10)
        self.assertEqual(result.returncode, expected_exit, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertNotIn(str(self.root), result.stdout)
        self.assertNotIn("private fixture", result.stdout)
        body = json.loads(result.stdout)
        if expected_exit:
            self.assertIn("stop", body)
        else:
            self.assertEqual(body["review"], "unassessed")
            self.assertEqual(body["files"], 5)
            self.assertEqual(body["commit"], self.commit)

    def test_intact_failure_does_not_become_approval(self):
        self.check(0)
        self.assertEqual(self.receipt.read_text(), "Fail")

    def test_nested_subject(self):
        self.packet = {"subject": {"repositories": self.repos}, "prompt": self.prompt.read_text()}
        write_json(self.folder / "subject.json", self.packet["subject"])
        self.freeze()
        self.check(0)

    def test_contradictory_declarations(self):
        self.packet["subject"] = self.repos
        self.packet["repositories"] = {"other": {"commit": "0" * 40}}
        self.freeze()
        self.check()

    def test_inline_prompt_mismatch(self):
        self.packet["prompt"] = "Unrelated instruction"
        self.freeze()
        self.check()

    def test_revision_and_pin(self):
        self.commit = "0" * 40
        self.check()
        self.commit = self.repos["example"]["commit"]
        self.pin = "0" * 64
        self.check()

    def test_source_receipt_and_prompt_changes(self):
        for path in [self.folder / "source/a", self.receipt, self.prompt]:
            with self.subTest(path=path):
                previous = path.read_bytes()
                path.write_bytes(previous + b"!")
                self.check()
                path.write_bytes(previous)

    def test_missing_extra_and_empty_scope(self):
        extra = self.folder / "private fixture"
        extra.touch()
        self.check()
        extra.unlink()
        self.receipt.unlink()
        self.check()
        self.freeze()
        self.check()

    def test_duplicate_key(self):
        frozen = self.root / "frozen.json"
        frozen.write_text('{"packet_sha256":"invalid",' + frozen.read_text()[1:])
        self.check()

    def test_link_to_matching_bytes(self):
        target = self.root.parent / "hidden"
        self.receipt.rename(target)
        self.receipt.symlink_to(target)
        self.check()

    def test_multiple_repositories_need_their_own_validator(self):
        self.repos["other"] = self.repos["example"]
        write_json(self.folder / "subject.json", self.repos)
        self.freeze()
        self.check()
