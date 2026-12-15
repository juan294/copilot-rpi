"""Scripts that run under pipefail must not pipe a producer into a reader that can stop early.

`printf '%s\\n' "$LIST" | grep -qx entry` reports "absent" when grep stops on its first match while printf still
writes a list larger than the pipe buffer. printf gets SIGPIPE and pipefail makes the whole pipeline fail.
"""

from pathlib import Path
import re
import subprocess
import unittest


ROOT = Path(__file__).resolve().parents[1]
MEMBERSHIP = ("templates/scripts/verify-counts.sh", "templates/scripts/verify-version.sh")
EARLY_EXIT = re.compile(
    r"(?<!\|)\|\s*(?:head\b|read\b|sed\s+(?:\S+\s+)?(?:\d+q\b|'[^'|]*[/\d;{ ]q['; }])|awk\s[^|]*\bexit\b"
    r"|grep\s(?:[^|]*\s)?(?:-[A-Za-z]*[qlm][A-Za-z0-9]*|--quiet|--silent|--max-count\S*)(?:\s|$))")


def bash(program):
    return subprocess.run(["bash", "-c", program], capture_output=True, text=True, timeout=60)


class PipefailTests(unittest.TestCase):
    def helper(self, script):
        match = re.search(r"^list_has\(\) \{.*\}$", (ROOT / script).read_text(), re.M)
        self.assertIsNotNone(match, script + " must define the one-line list_has helper")
        return match[0] + "\n"

    def test_the_pipeline_form_loses_a_present_entry(self):
        # The padding is made inside Bash because Linux limits the size of one argument.
        result = bash("set -uo pipefail\nLIST=$(printf 'first-entry\\n%1048576s\\n' x)\n"
                      "printf '%s\\n' \"$LIST\" | grep -qxF first-entry\necho \"$? ${PIPESTATUS[*]}\"")
        self.assertEqual("141 141 0", result.stdout.strip(), result.stderr)

    def test_list_has_finds_whole_literal_lines_in_a_large_list(self):
        for script in MEMBERSHIP:
            with self.subTest(script=script):
                result = bash("set -euo pipefail\n" + self.helper(script)
                              + "LIST=$(printf 'first-entry\\na.b\\n-x\\n%1048576s\\nlast' x)\n"
                              "for entry in first-entry a.b -x last; do list_has \"$entry\" \"$LIST\"; done\n"
                              "for entry in first a a.. 'entry' '*' las; do ! list_has \"$entry\" \"$LIST\" || exit 9; done\necho ok")
                self.assertEqual("ok", result.stdout.strip(), result.stderr)

    def test_no_pipefail_script_pipes_into_a_reader_that_can_stop_early(self):
        found = []
        for path in sorted([*(ROOT / "templates").rglob("*.sh"), *(ROOT / "scripts").rglob("*.sh")]):
            text = path.read_text()
            if "pipefail" not in text:
                continue
            for number, line in enumerate(re.sub(r"\\\n|(?<=\|)\n", "  ", text).splitlines(), 1):
                if not line.lstrip().startswith("#") and EARLY_EXIT.search(line):
                    found.append(f"{path.relative_to(ROOT)}: {line.strip()[:100]}")
        self.assertEqual([], found)

    def test_the_guard_separates_early_readers_from_complete_ones(self):
        for line in ("a | grep -qx b", "a | grep -F b -q", "a | grep --quiet b", "a | grep -m1 b", "a | head -1", "a | sed 1q",
                     "a | sed '/x/q'", "a | awk 'NR==1{print;exit}'", "x=$(a | b | head -n 1)", "a | read -r b"):
            with self.subTest(line=line):
                self.assertRegex(line, EARLY_EXIT)
        for line in ("a | grep -c b", "a | grep -v \"^q$\"", "a | sed -n '1p'", "a | tail -1", "a || head -1 file",
                     "grep -q b file", "a | awk '{print $1}'", "a | sort -u"):
            with self.subTest(line=line):
                self.assertNotRegex(line, EARLY_EXIT)


if __name__ == "__main__":
    unittest.main()
