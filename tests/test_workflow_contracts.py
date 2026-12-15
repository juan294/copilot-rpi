"""Static contract checks for authored Copilot RPI workflows.

These checks validate instructions and scenario rubrics. Native agent behavior is
measured separately during qualification.
"""

import importlib.util
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "templates" / "skills"
FIXTURES = ROOT / "tests" / "fixtures" / "workflows"

OLD_PROMPTS = {
    "adopt", "bootstrap", "brainstorm", "debug", "describe-pr", "detach",
    "explore-release", "fix-ci", "implement", "plan", "pre-launch",
    "quality-review", "release", "remediate", "research", "status",
    "triage", "update-docs", "update", "validate",
}
NEW_WORKFLOWS = OLD_PROMPTS | {"assess", "tool-design"}


SPEC = importlib.util.spec_from_file_location("rpi_distribution_contracts", ROOT / "templates/scripts/rpi-distribution.py")
distribution = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(distribution)


def rendered(profile):
    """Every rendered product file of a profile as text."""
    outputs, _ = distribution.generated_files(ROOT, distribution.load_manifest(ROOT), profile)
    return {path: data.decode() for path, (data, _, _) in outputs.items()}


class WorkflowContracts(unittest.TestCase):
    def test_each_legacy_prompt_has_one_canonical_skill(self):
        prompts = {path.name.removesuffix(".prompt.md") for path in
                   (ROOT / "templates" / "prompts").glob("*.prompt.md")}
        self.assertEqual(OLD_PROMPTS, prompts)
        skills = {path.parent.name.removeprefix("rpi-") for path in
                  SKILLS.glob("rpi-*/SKILL.md")}
        self.assertEqual(NEW_WORKFLOWS, skills)
        self.assertEqual(NEW_WORKFLOWS, {path.parent.name.removeprefix("rpi-") for path in SKILLS.glob("*/SKILL.md")})

    def test_screenshot_intake_is_retired(self):
        manifest = json.loads((ROOT / "templates" / "distribution.json").read_text())
        ids = {item["id"] for item in manifest["components"]}
        self.assertFalse({"skill:process-errors", "prompt:process-errors"} & ids)
        self.assertNotIn("skill:process-errors", manifest["self_application"]["preserve"])
        self.assertNotIn(".github/prompts/process-errors.prompt.md", manifest["self_application"]["legacy_active"])
        self.assertFalse((ROOT / ".github" / "prompts" / "process-errors.prompt.md").exists())

    def test_skill_metadata_and_local_resources(self):
        for path in SKILLS.glob("*/SKILL.md"):
            with self.subTest(skill=path.parent.name):
                body = path.read_text()
                self.assertRegex(body, r"(?s)\A---\nname: [a-z][a-z0-9-]+\n")
                self.assertIn(f"name: {path.parent.name}\n", body)
                self.assertIn("description:", body)
                self.assertNotRegex(body, r"Model tier:|invoke this prompt in an? (Opus|Sonnet|Haiku) session")

    def test_every_named_resource_is_installed(self):
        for profile, entry, base in (("cli", ".github/skills/{}/SKILL.md", ".github/skills/{}/"),
                                     ("vscode-local", ".github/prompts/{}.prompt.md", ".github/prompts/{}/")):
            files = rendered(profile)
            for name in sorted("rpi-" + workflow for workflow in NEW_WORKFLOWS):
                body, home = files[entry.format(name)], base.format(name)
                if profile == "vscode-local":
                    body = body.replace(name + "/references/", "references/").replace(name + "/scripts/", "scripts/")
                for target in set(re.findall(r"(?:references|scripts)/[\w./-]+\.(?:md|py)", body)):
                    with self.subTest(profile=profile, skill=name, target=target):
                        # A named resource of another installed skill, or of the project, is written with its owner.
                        owners = [home] + [base.format("rpi-" + other) for other in NEW_WORKFLOWS if "rpi-" + other in body]
                        self.assertTrue(any(owner + target in files for owner in owners))

    def test_installed_text_names_only_this_client_and_no_upstream_numbers(self):
        foreign = re.compile(r"(?i)\bclaude\b|\bcodex\b|\banthropic\b|\bcc-rpi\b|\bavailable slots\b|/simplify\b"
                             r"|\bRules? #?\d+|\bErrors? #\d+|\$ARGUMENTS|AskUserQuestion")
        for path, text in rendered("cli").items():
            with self.subTest(path=path):
                # The only allowed mention protects a cc-rpi installation in the same project.
                text = re.sub(r"(?i)\ba cc-rpi installation in the same project\b", "", text)
                self.assertEqual([], [match[0] for match in foreign.finditer(text)])

    def test_triage_report_example_keeps_the_carried_items_contract(self):
        """Other tools parse this section: an exact heading and one bullet per carried ID."""
        body = (SKILLS / "rpi-triage" / "SKILL.md").read_text()
        report, = re.findall(r"(?ms)^```markdown\n(# Triage Report\n.*?)^```$", body)
        self.assertRegex(report, r"(?m)^> Generated on \d{4}-\d{2}-\d{2} \| \d+ reports processed \| ")
        self.assertRegex(report, r"(?m)^## Overall Status: (GREEN|YELLOW|RED)$")
        carried = report.split("\n## Carried Items\n", 1)[1].split("\n## ", 1)[0].strip().splitlines()
        self.assertTrue(carried)
        for line in carried:
            self.assertRegex(line, r"\A- [A-Z]+-\d+: \S")
        failures = report.split("\n## Agent Failures\n", 1)[1].split("\n## ", 1)[0].strip()
        self.assertTrue(failures.startswith("None"))
        self.assertIn("one bullet per carried ID under `## Carried Items`", body)

    def test_six_behavioral_rubrics(self):
        files = sorted(FIXTURES.glob("*.json"))
        self.assertEqual(6, len(files))
        for path in files:
            with self.subTest(scenario=path.stem):
                case = json.loads(path.read_text())
                self.assertEqual(path.stem, case["id"])
                for field in ("request", "skill", "expected_artifact_fields", "required_clauses", "positive_example", "negative_example", "prohibited_claims"):
                    self.assertTrue(case[field], f"{path}: empty {field}")
                body = (SKILLS / case["skill"] / "SKILL.md").read_text().lower()
                for clause in case["required_clauses"]:
                    self.assertIn(clause.lower(), body, f"{path}: {clause}")

    def test_portable_authority_boundaries(self):
        combined = "\n".join(path.read_text().lower() for path in SKILLS.glob("*/SKILL.md"))
        self.assertNotIn("@copilot issues", combined)
        self.assertNotIn("enable auto-merge", combined)
        self.assertNotIn("use a fix-and-repush loop", combined)
        for name in ("rpi-implement", "rpi-triage", "rpi-remediate", "rpi-release"):
            body = (SKILLS / name / "SKILL.md").read_text().lower()
            self.assertIn("local", body)
            self.assertIn("authoriz", body)
        triage = (SKILLS / "rpi-triage" / "SKILL.md").read_text().lower()
        self.assertIn("stop at that read-only briefing", triage)
        self.assertIn("only after explicit remediation authorization", triage)


if __name__ == "__main__":
    unittest.main()
