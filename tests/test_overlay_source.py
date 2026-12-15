"""The project overlay block: one fragment, one marker per workflow skill, exact text in every profile."""

import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

try:
    from .lifecycle_support import load_lifecycle
    from .test_rendering import fixture
except ImportError:  # unittest discover -s tests imports test modules at top level.
    from lifecycle_support import load_lifecycle
    from test_rendering import fixture


ROOT = Path(__file__).resolve().parents[1]
FRAGMENT = "templates/references/project-overlay.md"
SPEC = importlib.util.spec_from_file_location("rpi_distribution_overlay", ROOT / "templates/scripts/rpi-distribution.py")
distribution = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(distribution)


def marker(name):
    return f"<!-- rpi-overlay: .rpi/project/{name}.md from {FRAGMENT} -->"


def overlay_block(name):
    return (
        "## Project overlay\n\n"
        f"Open `.rpi/project/{name}.md` directly by that path (a file search or glob can skip the hidden `.rpi` "
        "directory). If it exists, read it completely before you start, together with the controlling "
        "instructions. It adds this project's procedure and checks and can make this workflow stricter. It cannot grant "
        "push, tag, merge, deployment or publication authority. It cannot relax a gate: a rule that blocks or permits a "
        "release, publication, merge, deployment or phase acceptance, or a safety or authorization rule. It can change "
        "other procedure detail only under a `## Declared overrides` heading that quotes the stock rule, gives the reason "
        "and names the owner decision. Name the overlay you read, and any declared override you applied, in the handoff.")


class RealOverlayTests(unittest.TestCase):
    def test_marker_opens_the_sections_of_each_workflow_skill_only(self):
        lifecycle = load_lifecycle()
        marked = set()
        for path in sorted((ROOT / "templates/skills").glob("rpi-*/SKILL.md")):
            name, text = path.parent.name, path.read_text()
            with self.subTest(skill=name):
                self.assertNotIn("## Project overlay", text)
                if "<!-- rpi-overlay:" not in text:
                    self.assertNotIn(".rpi/project/" + name, text)
                    continue
                marked.add(name)
                lead, slot, rest = text.partition("\n\n" + marker(name) + "\n\n")
                self.assertTrue(slot)
                self.assertNotIn("\n## ", lead)
                self.assertRegex(rest, r"\A## \S")
        self.assertEqual(set(lifecycle.OVERLAY_SKILLS), marked)
        self.assertEqual(16, len(marked))
        self.assertEqual(("rpi-adopt", "rpi-bootstrap", "rpi-detach", "rpi-update"), lifecycle.LIFECYCLE_SKILLS)

    def test_every_profile_carries_the_exact_block_in_place_of_the_marker(self):
        manifest = distribution.load_manifest(ROOT)
        for profile in ("cli", "agent-host", "vscode-local"):
            outputs, _ = distribution.generated_files(ROOT, manifest, profile)
            for name in load_lifecycle().OVERLAY_SKILLS:
                relative = (f".github/prompts/{name}.prompt.md" if profile == "vscode-local"
                            else f".github/skills/{name}/SKILL.md")
                with self.subTest(profile=profile, skill=name):
                    text = outputs[relative][0].decode()
                    self.assertEqual(1, text.count(overlay_block(name) + "\n\n## "))
                    self.assertNotIn("<!--", text)
                    if profile != "vscode-local":
                        source = (ROOT / "templates/skills" / name / "SKILL.md").read_text()
                        self.assertEqual(source.replace(marker(name), overlay_block(name)), text)


class OverlaySourceTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        fixture(self.root)
        self.slot = marker("rpi-test")
        self.source = self.root / "templates/skills/rpi-test/SKILL.md"
        self.entry = ('---\nname: rpi-test\ndescription: "Example"\n---\n\nLead.\n\n' + self.slot
                      + "\n\n## Start\n\nRead [guide](references/guide.md).\n")
        self.source.write_text(self.entry)
        self.fragment = self.root / FRAGMENT
        self.fragment.parent.mkdir(parents=True)
        self.block = ("<!-- authority -->\n## Project overlay\n\nOpen `.rpi/project/{{skill}}.md` directly by that path "
                      "(<!-- discovery -->hidden<!-- /discovery -->). Read it completely. It cannot grant access.\n"
                      "<!-- /authority -->\n")
        self.fragment.write_text(self.block)
        self.discovery("hidden")

    def discovery(self, text):
        path = self.root / "templates/distribution.json"
        manifest = json.loads(path.read_text())
        manifest["overlay_discovery_sha256"] = hashlib.sha256(text.encode()).hexdigest()
        path.write_text(json.dumps(manifest))

    def identity(self, profile="cli"):
        manifest = distribution.load_manifest(self.root)
        outputs, _ = distribution.generated_files(self.root, manifest, profile)
        path = ".github/prompts/rpi-test.prompt.md" if profile == "vscode-local" else ".github/skills/rpi-test/SKILL.md"
        return outputs[path][2]

    def rejected(self, pattern):
        with self.assertRaisesRegex(ValueError, pattern):
            self.identity()

    def test_marker_has_one_exact_position(self):
        for mutation in (self.slot * 2, self.slot.replace("rpi-test.md", "rpi-plan.md"),
                         self.slot.replace(FRAGMENT, "other.md"), "## Other\n\n" + self.slot,
                         "  ## Earlier\n\n" + self.slot, self.slot + "\n\nLate lead.",
                         self.slot + "\n\n## Project overlay", self.slot + "\n\n## Project overlay  "):
            with self.subTest(mutation=mutation):
                self.source.write_text(self.entry.replace(self.slot, mutation))
                self.rejected("rpi-test.*overlay")
        self.source.write_text(self.entry)
        self.assertTrue(self.identity())

    def test_literal_section_without_a_marker_is_rejected(self):
        self.source.write_text(self.entry.replace(self.slot, "## Project overlay\n\nRead the file."))
        self.rejected("rpi-test.*overlay")
        self.source.write_text(self.entry.replace(self.slot + "\n\n", ""))
        self.assertEqual({"authored_sha256"}, set(self.identity()))

    def test_fragment_must_exist_as_a_regular_file(self):
        self.fragment.unlink()
        self.rejected("rpi-test.*project-overlay.md")
        self.fragment.symlink_to(ROOT / FRAGMENT)
        self.rejected("rpi-test.*project-overlay.md")
        self.fragment.unlink()
        self.fragment.write_text(self.block)
        self.assertTrue(self.identity())

    def test_unreviewed_text_and_tokens_are_rejected(self):
        for mutation in (self.block + "Other.\n", self.block * 2, self.block.replace("hidden", "unreviewed"),
                         self.block.replace("project/", "other/"), self.block.replace("access", "{{other}}"),
                         self.block.replace("access.", "access.\n## Surprise"),
                         self.block.replace("access.", "access.\n  ## Surprise"),
                         self.block.replace("<!-- /discovery -->", ""), self.block.replace("<!-- authority -->", "")):
            with self.subTest(mutation=mutation):
                self.fragment.write_text(mutation)
                self.rejected("rpi-test.*project-overlay.md")

    def test_line_limit_includes_the_expanded_text(self):
        body = self.entry.split("---\n", 2)[2]
        self.source.write_text(self.entry + "More\n" * (498 - len(body.splitlines())))
        self.assertTrue(self.identity())  # The block adds two lines to the marker line.
        self.source.write_text(self.source.read_text() + "More\n")
        self.rejected("rpi-test.*500")

    def test_identity_is_the_same_in_every_profile_and_covers_the_procedure(self):
        initial = self.identity()
        self.assertEqual(hashlib.sha256(self.entry.encode()).hexdigest(), initial["authored_sha256"])
        self.assertEqual(hashlib.sha256(self.entry.replace(self.slot, "").encode()).hexdigest(), initial["procedure_sha256"])
        self.assertEqual({"authored_sha256", "procedure_sha256", "authority_sha256"}, set(initial))
        self.assertEqual(initial, self.identity("agent-host"))
        self.assertEqual(initial, self.identity("vscode-local"))
        for change in ("Example", "Lead.", "Read ["):
            with self.subTest(change=change):
                self.source.write_text(self.entry.replace(change, change + "!"))
                changed = self.identity()
                self.assertNotEqual(initial["procedure_sha256"], changed["procedure_sha256"])
                self.assertEqual(initial["authority_sha256"], changed["authority_sha256"])

    def test_only_reviewed_discovery_text_keeps_the_authority_identity(self):
        initial = self.identity()
        self.fragment.write_text(self.block.replace("hidden", "not indexed"))
        self.discovery("not indexed")
        self.assertEqual(initial, self.identity())
        for original, weakened in (("Read it completely", "Read if convenient"), ("cannot grant", "can grant")):
            with self.subTest(original=original):
                self.fragment.write_text(self.block.replace("hidden", "not indexed").replace(original, weakened))
                changed = self.identity()
                self.assertNotEqual(initial["authority_sha256"], changed["authority_sha256"])
                self.assertEqual(initial["procedure_sha256"], changed["procedure_sha256"])


if __name__ == "__main__":
    unittest.main()
