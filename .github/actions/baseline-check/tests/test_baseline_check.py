import unittest

from baseline_check import DEFAULT_BASELINE, evaluate

EDITORCONFIG = """\
root = true

[*]
charset = utf-8
indent_size = 2
"""

GITATTRIBUTES = """\
* text=auto eol=lf

*.png binary
"""

DEPENDABOT = ".github/dependabot.yml"
DEPENDABOT_SKELETON = """\
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule:
      interval: weekly
    groups:
      github-actions:
        patterns:
          - "*"
"""
BASELINE_COOLDOWN = """\
    cooldown:
      default-days: 14
      exclude:
        - aprbrown-development/Standards
"""


def run(repo_files, baseline_files=None, deviations=None):
    return evaluate(baseline_files or {".editorconfig": EDITORCONFIG}, repo_files, deviations or {})


class EvaluateTests(unittest.TestCase):
    def test_repo_file_identical_to_the_baseline_passes(self):
        summary, exit_code = run({".editorconfig": EDITORCONFIG})

        self.assertEqual(exit_code, 0)
        self.assertIn("matches the baseline", summary)

    def test_editorconfig_value_differing_from_the_baseline_fails_naming_section_and_key(self):
        summary, exit_code = run({".editorconfig": EDITORCONFIG.replace("indent_size = 2", "indent_size = 4")})

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 rule drifts from the baseline.**", summary)
        self.assertIn("| `.editorconfig` | `[*] indent_size` | `2` | `4` |", summary)

    def test_repo_rules_beyond_the_baseline_pass(self):
        repo_editorconfig = EDITORCONFIG + "\n# The repo's own rules.\n[*.cs]\ndotnet_diagnostic.MA0048.severity = none\n"

        _, exit_code = run({".editorconfig": repo_editorconfig})

        self.assertEqual(exit_code, 0)

    def test_baseline_rule_the_repo_omits_drifts_as_missing(self):
        summary, exit_code = run({".editorconfig": EDITORCONFIG.replace("charset = utf-8\n", "")})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.editorconfig` | `[*] charset` | `utf-8` | missing |", summary)

    def test_missing_repo_file_drifts_once_as_the_whole_file(self):
        summary, exit_code = run({".editorconfig": None})

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 rule drifts from the baseline.**", summary)
        self.assertIn("| `.editorconfig` | whole file | present | missing |", summary)

    def test_gitattributes_with_the_baselines_attributes_and_its_own_patterns_passes(self):
        repo_gitattributes = "*       text=auto   eol=lf\n*.png   binary\n\nfixtures/*.csv -text\n"

        _, exit_code = run({".gitattributes": repo_gitattributes}, baseline_files={".gitattributes": GITATTRIBUTES})

        self.assertEqual(exit_code, 0)

    def test_gitattributes_pattern_lacking_a_baseline_attribute_drifts_naming_pattern_and_attribute(self):
        repo_gitattributes = "* text=auto\n*.png binary\n"

        summary, exit_code = run({".gitattributes": repo_gitattributes}, baseline_files={".gitattributes": GITATTRIBUTES})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.gitattributes` | `* eol` | `eol=lf` | missing |", summary)

    def test_gitattributes_later_line_wins_over_an_earlier_one_for_the_same_attribute(self):
        repo_gitattributes = GITATTRIBUTES + "*.png -binary\n"

        summary, exit_code = run({".gitattributes": repo_gitattributes}, baseline_files={".gitattributes": GITATTRIBUTES})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.gitattributes` | `*.png binary` | `binary` | `-binary` |", summary)

    def test_dependabot_with_the_skeletons_entries_among_its_own_passes(self):
        repo_dependabot = """\
version: 2
updates:
  - package-ecosystem: "nuget"
    directory: "/"
    schedule:
      interval: "weekly"
  - package-ecosystem: "github-actions" # Bumps Standards' release tags too.
    directory: "/"
    target-branch: "main"
    schedule:
      interval: "weekly"
    groups:
      github-actions-all:
        patterns: ["*"]
"""

        _, exit_code = run({DEPENDABOT: repo_dependabot}, baseline_files={DEPENDABOT: DEPENDABOT_SKELETON})

        self.assertEqual(exit_code, 0)

    def test_dependabot_without_a_skeleton_entry_drifts_naming_ecosystem_and_directory(self):
        repo_dependabot = "version: 2\nupdates:\n  - package-ecosystem: nuget\n    directory: /\n"

        summary, exit_code = run({DEPENDABOT: repo_dependabot}, baseline_files={DEPENDABOT: DEPENDABOT_SKELETON})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/dependabot.yml` | `updates github-actions /` | `present` | missing |", summary)

    def test_dependabot_skeleton_entry_without_its_groups_drifts(self):
        repo_dependabot = "version: 2\nupdates:\n  - package-ecosystem: github-actions\n    directory: /\n    schedule:\n      interval: daily\n"

        summary, exit_code = run({DEPENDABOT: repo_dependabot}, baseline_files={DEPENDABOT: DEPENDABOT_SKELETON})

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 rule drifts from the baseline.**", summary)
        self.assertIn("| `.github/dependabot.yml` | `updates github-actions / groups` | `present` | missing |", summary)

    def test_dependabot_copy_of_the_baseline_without_its_cooldown_drifts(self):
        baseline = (DEFAULT_BASELINE / DEPENDABOT).read_text()
        without_cooldown = baseline.replace(BASELINE_COOLDOWN, "")
        self.assertNotEqual(without_cooldown, baseline)

        summary, exit_code = run({DEPENDABOT: without_cooldown}, baseline_files={DEPENDABOT: baseline})

        self.assertEqual(exit_code, 1)
        self.assertIn("| `.github/dependabot.yml` | `updates github-actions / cooldown` | `present` | missing |", summary)

    def test_declared_deviation_passes_listing_its_reason(self):
        deviation = {"file": ".editorconfig", "rule": "[*] indent_size", "reason": "The C# solution indents by 4."}

        summary, exit_code = run(
            {".editorconfig": EDITORCONFIG.replace("indent_size = 2", "indent_size = 4")},
            deviations={"deviations": [deviation]},
        )

        self.assertEqual(exit_code, 0)
        self.assertIn("1 Deviation in force:", summary)
        self.assertIn("| `.editorconfig` | `[*] indent_size` | `2` | `4` | The C# solution indents by 4. |", summary)

    def test_deviation_without_a_rule_covers_the_whole_file(self):
        deviation = {"file": ".editorconfig", "reason": "Formatting rules arrive with the C# migration."}

        summary, exit_code = run({".editorconfig": None}, deviations={"deviations": [deviation]})

        self.assertEqual(exit_code, 0)
        self.assertIn("| `.editorconfig` | whole file | present | missing | Formatting rules arrive with the C# migration. |", summary)

    def test_deviation_without_a_reason_is_invalid(self):
        deviation = {"file": ".editorconfig", "rule": "[*] indent_size"}

        summary, exit_code = run(
            {".editorconfig": EDITORCONFIG.replace("indent_size = 2", "indent_size = 4")},
            deviations={"deviations": [deviation]},
        )

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 invalid Deviation:**", summary)
        self.assertIn("- `.editorconfig` `[*] indent_size` has no `reason`.", summary)

    def test_deviation_naming_no_baseline_rule_is_invalid(self):
        deviation = {"file": ".editorconfig", "rule": "[*.cs] indent_size", "reason": "C# indents by 4."}

        summary, exit_code = run({".editorconfig": EDITORCONFIG}, deviations={"deviations": [deviation]})

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 invalid Deviation:**", summary)
        self.assertIn("- `.editorconfig` `[*.cs] indent_size` names no baseline rule.", summary)

    def test_deviation_naming_no_baseline_file_is_left_to_the_pipeline_check(self):
        deviations = [
            {"file": ".github/workflows/ci.yml", "rule": "concurrency", "reason": "Deploys must never overlap."},
            {"file": ".prettierrc"},
        ]

        summary, exit_code = run({".editorconfig": EDITORCONFIG}, deviations={"deviations": deviations})

        self.assertEqual(exit_code, 0)
        self.assertNotIn("ci.yml", summary)
        self.assertNotIn(".prettierrc", summary)

    def test_deviation_from_a_rule_the_repo_matches_is_listed_for_removal_without_failing(self):
        deviation = {"file": ".editorconfig", "rule": "[*] indent_size", "reason": "The C# solution indents by 4."}

        summary, exit_code = run({".editorconfig": EDITORCONFIG}, deviations={"deviations": [deviation]})

        self.assertEqual(exit_code, 0)
        self.assertIn("1 Deviation the repo no longer needs; remove it:", summary)
        self.assertIn("- `.editorconfig` `[*] indent_size`", summary)

    def test_rule_deviation_in_a_missing_file_is_not_listed_for_removal(self):
        deviation = {"file": ".editorconfig", "rule": "[*] indent_size", "reason": "The C# solution indents by 4."}

        summary, _ = run({".editorconfig": None}, deviations={"deviations": [deviation]})

        self.assertNotIn("no longer needs", summary)


if __name__ == "__main__":
    unittest.main()
