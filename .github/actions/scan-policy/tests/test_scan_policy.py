import datetime
import unittest

from scan_policy import evaluate

TODAY = datetime.date(2026, 10, 20)
ROOT = "/tmp/runner/work/Mixologist/Mixologist"
LOCKFILE = f"{ROOT}/src/Web/packages.lock.json"


def vuln(id_, fixed="13.0.1", severity=None, aliases=(), package="Newtonsoft.Json", ecosystem="NuGet"):
    events = [{"introduced": "0"}] + ([{"fixed": fixed}] if fixed else [])
    database_specific = {"severity": severity} if severity else {}
    return {
        "id": id_,
        "aliases": list(aliases),
        "database_specific": database_specific,
        "affected": [{
            "package": {"name": package, "ecosystem": ecosystem},
            "ranges": [{"type": "ECOSYSTEM", "events": events}],
        }],
    }


def package(vulns, max_severity="", name="Newtonsoft.Json", version="12.0.3", ecosystem="NuGet"):
    groups = [
        {"ids": [v["id"]], "aliases": [v["id"], *v["aliases"]], "max_severity": max_severity}
        for v in vulns
    ]
    return {**clean_package(name, version, ecosystem), "vulnerabilities": vulns, "groups": groups}


def clean_package(name="Serilog", version="3.1.1", ecosystem="NuGet"):
    return {"package": {"name": name, "version": version, "ecosystem": ecosystem}}


def source(*packages, path=LOCKFILE):
    return {"source": {"path": path, "type": "lockfile"}, "packages": list(packages)}


def results(*packages):
    return {"results": [source(*packages)]}


def run(osv_results, osv_config=None, trivy_ignore=""):
    return evaluate(osv_results, osv_config or {}, trivy_ignore, TODAY, root=ROOT)


class EvaluateTests(unittest.TestCase):
    def test_no_lockfiles_passes_saying_nothing_was_scanned(self):
        summary, exit_code = run({"results": []})

        self.assertEqual(exit_code, 0)
        self.assertIn("nothing was scanned", summary)

    def test_clean_lockfiles_pass_saying_how_many_were_scanned_and_no_vulnerabilities_found(self):
        osv_results = {"results": [
            source(clean_package()),
            source(clean_package(name="six", version="1.16.0", ecosystem="PyPI"), path=f"{ROOT}/requirements.txt"),
        ]}

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 0)
        self.assertNotIn("nothing was scanned", summary)
        self.assertIn("Scanned 2 lockfiles; no vulnerabilities found.", summary)

    def test_clean_packages_beside_a_finding_are_left_out_of_the_table(self):
        osv_results = results(clean_package(), package([vuln("GHSA-29mw-wpgm-hmr9")], max_severity="5.3"))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 0)
        self.assertIn("1 finding listed without failing:", summary)
        self.assertIn("| Newtonsoft.Json | 12.0.3 | GHSA-29mw-wpgm-hmr9 | MEDIUM |", summary)
        self.assertNotIn("Serilog", summary)
        self.assertNotIn("no vulnerabilities found", summary)

    def test_fixable_high_fails_listing_package_version_id_severity_and_fix(self):
        osv_results = results(package([vuln("GHSA-5crp-9r3c-p9vr", fixed="13.0.1")], max_severity="7.5"))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 1)
        self.assertIn("**1 finding fails the Scan.**", summary)
        self.assertIn(
            "| Newtonsoft.Json | 12.0.3 | GHSA-5crp-9r3c-p9vr | HIGH | 13.0.1 | `src/Web/packages.lock.json` |",
            summary,
        )

    def test_fix_is_found_when_the_advisory_spells_the_package_name_differently(self):
        osv_results = results(
            package([vuln("GHSA-5crp-9r3c-p9vr", package="newtonsoft.json")], max_severity="7.5"),
            package(
                [vuln("PYSEC-2026-1", package="typing_extensions", ecosystem="PyPI", fixed="4.12.0")],
                max_severity="7.5", name="typing-extensions", version="4.0.0", ecosystem="PyPI",
            ),
        )

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 1)
        self.assertIn("| GHSA-5crp-9r3c-p9vr | HIGH | 13.0.1 |", summary)
        self.assertIn("| PYSEC-2026-1 | HIGH | 4.12.0 |", summary)

    def test_fixable_critical_fails(self):
        osv_results = results(package([vuln("GHSA-xvch-5gv4-984h", fixed="1.2.6")], max_severity="9.8"))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 1)
        self.assertIn("| GHSA-xvch-5gv4-984h | CRITICAL | 1.2.6 |", summary)

    def test_unfixable_high_is_listed_without_failing(self):
        osv_results = results(package([vuln("GHSA-c2m4-w5hm-vqjw", fixed=None)], max_severity="7.5"))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 0)
        self.assertIn("| GHSA-c2m4-w5hm-vqjw | HIGH | none |", summary)

    def test_fixable_vulnerability_without_a_severity_counts_as_high_and_fails(self):
        osv_results = results(package([vuln("GHSA-2qrg-x229-3v8q", fixed="2.0.0")], max_severity=""))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 1)
        self.assertIn("| GHSA-2qrg-x229-3v8q | UNKNOWN (counted as HIGH) | 2.0.0 |", summary)

    def test_fixable_medium_and_low_are_listed_without_failing(self):
        osv_results = results(
            package([vuln("GHSA-29mw-wpgm-hmr9")], max_severity="5.3"),
            package([vuln("GHSA-8r8j-xvfj-36f9")], max_severity="3.1", name="Serilog", version="2.10.0"),
        )

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 0)
        self.assertIn("| GHSA-29mw-wpgm-hmr9 | MEDIUM |", summary)
        self.assertIn("| GHSA-8r8j-xvfj-36f9 | LOW |", summary)

    def test_advisory_severity_stands_in_for_a_missing_cvss_score(self):
        osv_results = results(package([vuln("GHSA-f23m-r3pf-42rh", severity="MODERATE")], max_severity=""))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 0)
        self.assertIn("| GHSA-f23m-r3pf-42rh | MEDIUM |", summary)

    def test_malicious_package_without_a_fix_fails(self):
        osv_results = results(package(
            [vuln("MAL-2025-20690", fixed=None, package="flatmap-stream", ecosystem="npm")],
            name="flatmap-stream", version="0.1.1", ecosystem="npm",
        ))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 1)
        self.assertIn("| flatmap-stream | 0.1.1 | MAL-2025-20690 | MALICIOUS | none |", summary)

    def test_malicious_package_known_by_an_alias_fails_even_with_a_fix(self):
        osv_results = results(package([vuln("GHSA-9x64-5r7x-2q53", aliases=["MAL-2022-1234"], fixed="0.2.0")], max_severity="2.0"))

        summary, exit_code = run(osv_results)

        self.assertEqual(exit_code, 1)
        self.assertIn("| GHSA-9x64-5r7x-2q53 | MALICIOUS | 0.2.0 |", summary)

    def test_exception_for_a_malicious_package_is_rejected(self):
        osv_config = {"IgnoredVulns": [
            {"id": "MAL-2025-20690", "ignoreUntil": datetime.date(2026, 12, 31), "reason": "Pinned by a vendor SDK."},
        ]}

        summary, exit_code = run(results(), osv_config=osv_config)

        self.assertEqual(exit_code, 1)
        self.assertIn("`MAL-2025-20690`", summary)
        self.assertIn("can never be an Exception", summary)

    def test_exception_without_a_reason_is_rejected(self):
        osv_config = {"IgnoredVulns": [{"id": "GHSA-5crp-9r3c-p9vr", "ignoreUntil": datetime.date(2026, 12, 31)}]}

        summary, exit_code = run(results(), osv_config=osv_config)

        self.assertEqual(exit_code, 1)
        self.assertIn("`GHSA-5crp-9r3c-p9vr` has no `reason`", summary)

    def test_exception_without_an_expiry_is_rejected(self):
        osv_config = {"IgnoredVulns": [{"id": "GHSA-5crp-9r3c-p9vr", "reason": "Only parses our own config files."}]}

        summary, exit_code = run(results(), osv_config=osv_config)

        self.assertEqual(exit_code, 1)
        self.assertIn("`GHSA-5crp-9r3c-p9vr` has no `ignoreUntil`", summary)

    def test_package_override_that_ignores_findings_is_rejected(self):
        osv_config = {"PackageOverrides": [
            {"name": "Newtonsoft.Json", "ecosystem": "NuGet", "ignore": True, "reason": "Vendored."},
            {"name": "Serilog", "vulnerability": {"ignore": True}, "reason": "Vendored."},
        ]}

        summary, exit_code = run(results(), osv_config=osv_config)

        self.assertEqual(exit_code, 1)
        self.assertIn("`Newtonsoft.Json` ignores", summary)
        self.assertIn("`Serilog` ignores", summary)

    def test_secret_exception_without_an_expiry_is_rejected(self):
        trivy_ignore = """\
secrets:
  - id: aws-access-key-id
    paths:
      - "tests/fixtures/credentials.json"
    statement: AWS's documented example key, used as test data.
"""

        summary, exit_code = run(results(), trivy_ignore=trivy_ignore)

        self.assertEqual(exit_code, 1)
        self.assertIn("`.trivyignore.yaml`: `aws-access-key-id` has no `expired_at`", summary)

    def test_secret_exception_without_a_statement_is_rejected(self):
        trivy_ignore = """\
# Test fixtures only.
secrets:
- id: github-pat
  expired_at: 2026-12-31
"""

        summary, exit_code = run(results(), trivy_ignore=trivy_ignore)

        self.assertEqual(exit_code, 1)
        self.assertIn("`.trivyignore.yaml`: `github-pat` has no `statement`", summary)

    def test_valid_exception_passes_and_is_listed_with_its_reason_and_expiry(self):
        osv_config = {"IgnoredVulns": [
            {"id": "GHSA-5crp-9r3c-p9vr", "ignoreUntil": datetime.date(2026, 12, 31), "reason": "Only parses our own config files."},
        ]}

        summary, exit_code = run(results(), osv_config=osv_config)

        self.assertEqual(exit_code, 0)
        self.assertIn("| `osv-scanner.toml` | GHSA-5crp-9r3c-p9vr | 2026-12-31 | Only parses our own config files. |", summary)

    def test_secret_exception_is_read_whatever_the_indent_of_earlier_sections(self):
        trivy_ignore = """\
vulnerabilities:
- id: CVE-2026-0001
secrets:
  - id: github-pat
    expired_at: 2026-12-31
"""

        summary, exit_code = run(results(), trivy_ignore=trivy_ignore)

        self.assertEqual(exit_code, 1)
        self.assertIn("`github-pat` has no `statement`", summary)

    def test_valid_secret_exception_passes_and_is_listed_with_its_statement_and_expiry(self):
        trivy_ignore = """\
vulnerabilities:
  - id: CVE-2026-0001
secrets:
  - id: aws-access-key-id
    paths:
      - tests/fixtures/credentials.json
    statement: "AWS's documented example key, used as test data."
    expired_at: 2027-01-31  # review with the fixtures
misconfigurations: []
"""

        summary, exit_code = run(results(), trivy_ignore=trivy_ignore)

        self.assertEqual(exit_code, 0)
        self.assertIn(
            "| `.trivyignore.yaml` | aws-access-key-id | 2027-01-31 | AWS's documented example key, used as test data. |",
            summary,
        )
        self.assertNotIn("CVE-2026-0001", summary)

    def test_secret_exceptions_in_flow_style_are_refused(self):
        trivy_ignore = """\
# Test fixtures only.
secrets: [{id: github-pat}]
"""

        with self.assertRaisesRegex(ValueError, r"^line 2: write `secrets` as a block list$"):
            run(results(), trivy_ignore=trivy_ignore)

    def test_secret_exception_in_unsupported_yaml_is_refused(self):
        trivy_ignore = """\
secrets:
  - id: github-pat
    expired_at: 2026-12-31
  - {id: aws-access-key-id}
"""

        with self.assertRaisesRegex(ValueError, r"^line 4: unsupported YAML in `secrets`: \{id: aws-access-key-id\}$"):
            run(results(), trivy_ignore=trivy_ignore)

    def test_empty_secrets_section_means_no_secret_exceptions(self):
        trivy_ignore = """\
secrets: []
misconfigurations:
  - id: AVD-DS-0002
"""

        summary, exit_code = run(results(), trivy_ignore=trivy_ignore)

        self.assertEqual(exit_code, 0)
        self.assertNotIn("Exception", summary)

    def test_expired_exception_is_not_listed_as_in_force(self):
        osv_config = {"IgnoredVulns": [
            {"id": "GHSA-5crp-9r3c-p9vr", "ignoreUntil": datetime.date(2026, 10, 19), "reason": "Only parses our own config files."},
        ]}

        summary, exit_code = run(results(), osv_config=osv_config)

        self.assertEqual(exit_code, 0)
        self.assertNotIn("GHSA-5crp-9r3c-p9vr", summary)


if __name__ == "__main__":
    unittest.main()
