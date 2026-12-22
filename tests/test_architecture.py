"""Exercise the installed skills without a checkout, network or external packages."""
import csv
from datetime import date
import doctest
from hashlib import sha256
import importlib.util
from itertools import combinations, product
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import collection


class ArchitectureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        folder = tempfile.TemporaryDirectory()
        cls.addClassCleanup(folder.cleanup)
        cls.dest = Path(folder.name) / "skills"
        rows = collection.select(collection.validate(ROOT), [], ["engineering/architecture"], False)
        collection.install(ROOT, rows, cls.dest)

    def tool(self, skill, name):
        path = self.dest / skill / "scripts" / (name + ".py")
        spec = importlib.util.spec_from_file_location("pilot_" + name, path)
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module

    def test_installed_examples(self):
        for skill, name in [("change-impact-analysis", "impact"),
                            ("verification-planning", "plan"), ("context-budgeting", "budget"),
                            ("failure-memory", "recall"), ("decision-inheritance", "scope"),
                            ("evidence-reuse", "reuse")]:
            with self.subTest(skill=skill):
                result = doctest.testmod(self.tool(skill, name), verbose=False)
                self.assertGreater(result.attempted, 0)
                self.assertEqual(result.failed, 0)

    def test_deleted_edge_and_unknown_consumer(self):
        impact = self.tool("change-impact-analysis", "impact").impact
        a = {"props": (), "core": ("props",), "api": ("core",), "other": ()}
        b = {**a, "core": (), "tests": None}
        paths, unknown = impact(a, b, {"props"})
        self.assertEqual(paths["api"], ("props", "core", "api"))
        self.assertNotIn("other", paths)
        self.assertEqual(unknown, ("tests",))
        self.assertEqual(impact(a, a, {"unlisted"})[1], ("unlisted",))
        self.assertEqual(impact(a, {**a, "api": ("lost",)}, {"core"})[1], ("lost",))

    def test_scalar_dependency_is_never_split_into_characters(self):
        impact = self.tool("change-impact-analysis", "impact").impact
        graph = {"ab": (), "a": (), "b": (), "api": "ab"}
        paths, gaps = impact(graph, graph, {"ab"})
        self.assertIn("api", paths)
        self.assertEqual(gaps, ())
        self.assertEqual(set(impact(graph, graph, {"a"})[0]), {"a"})

    def test_whole_coverage_labels_only(self):
        plan = self.tool("verification-planning", "plan").plan
        checks = {"native": (4, ()), "full": (12, ("a", "b")), "AB": (1, "ab")}
        self.assertEqual(plan(checks, {"native"}, {"a", "b"}, complete=True),
                         (("full", "native"), ()))
        self.assertEqual(plan(checks, {"native"}, {"ab"}, complete=True),
                         (("AB", "native"), ()))
        self.assertTrue(plan({"x": (1, (" ",))}, set(), {" "}, complete=True)[1])

    def test_every_three_node_graph_including_cycles(self):
        impact = self.tool("change-impact-analysis", "impact").impact
        nodes = "abc"
        for flags in product((False, True), repeat=9):
            edges = {edge for edge, flag in zip(product(nodes, repeat=2), flags) if flag}
            g = {n: tuple(b for a, b in edges if a == n) for n in nodes}
            paths, gaps = impact(g, g, {"a"})
            # A shortest simple path has at most two edges on three vertices.
            expected = {"a"} | {u for u, v in edges if v == "a"}
            expected |= {u for u, v in edges if v in expected}
            self.assertEqual((set(paths), gaps), (expected, ()))
            for node, path in paths.items():
                self.assertEqual((path[0], path[-1]), ("a", node))
                self.assertEqual(len(set(path)), len(path))
                self.assertTrue(all((b, a) in edges for a, b in zip(path, path[1:])))
                if (node, "a") in edges:
                    self.assertLessEqual(len(path), 2)

    def test_planning_respects_mandatory_and_falls_back(self):
        plan = self.tool("verification-planning", "plan").plan
        checks = {"build": (9, ()), "full": (4, ("a", "b")), "a": (1, ("a",)), "b": (1, ("b",))}
        self.assertEqual(plan(checks, {"build"}, {"a", "b"}, complete=True)[0], ("a", "b", "build"))
        for required, needs, complete in [({"build"}, {"a"}, False), ({"missing"}, {"a"}, True),
                                         (set(), set(), True), (set(), {"c"}, True),
                                         (set(), set(map(str, range(14))), True)]:
            chosen, reasons = plan(checks, required, needs, complete=complete)
            self.assertEqual(set(chosen), set(checks))
            self.assertTrue(reasons)
        self.assertTrue(plan({"x": (True, ("a",))}, set(), {"a"}, complete=True)[1])

    def test_lowest_declared_cost_against_exhaustive_subsets(self):
        plan = self.tool("verification-planning", "plan").plan
        for costs in product((0, 1, 3), repeat=4):
            checks = dict(zip("abcd", zip(costs, [("x", "y"), ("y", "z"), ("x",), ("z",)])))
            choices = [s for n in range(5) for s in combinations(checks, n)
                       if set("xyz") <= {x for i in s for x in checks[i][1]}]
            def score(s):
                return sum(checks[i][0] for i in s), len(s), s
            self.assertEqual(plan(checks, set(), set("xyz"), complete=True), (min(choices, key=score), ()))

    def test_recall_keeps_unresolved_fix_and_ignores_word_matches(self):
        recall = self.tool("failure-memory", "recall").recall
        rows = [("import", "core", "deps", "bad1", "regression", None),
                ("other", "ui", "text", "bad2", "import", "fixed")]
        self.assertEqual(recall(rows, {"core"}, "deps"), (rows[0],))
        self.assertEqual(recall(rows, {"core"}, "wording"), ())
        self.assertEqual(recall(rows * 2, {"core"}, "deps"), (rows[0],))
        self.assertEqual(recall(rows, {"core"}, ""), ())
        self.assertEqual(recall(rows, "core-admin", "deps"), ())

    def test_decision_limits_and_expiry(self):
        scope = self.tool("decision-inheritance", "scope").scope
        inputs = dict(approved=True, revision="r1", expected="r1", consumer="core",
                      consumers={"core"}, conditions_match=True, conflict=False,
                      on=date(2027, 1, 10), start=date(2027, 1, 1), end=date(2027, 1, 10))
        self.assertEqual(scope(**inputs), "applicable")
        for change in [dict(conflict=True), dict(consumer="sibling"), dict(expected="r2"),
                       dict(on=date(2027, 1, 11)), dict(conditions_match=None), dict(approved=False),
                       dict(revision=" ", expected=" ", consumer=" ", consumers={" "}),
                       dict(consumers="core-admin"), dict(consumers={"core", ""}),
                       dict(approved=1), dict(on=date(2026, 12, 31)), dict(revision="", expected="")]:
            self.assertNotEqual(scope(**{**inputs, **change}), "applicable")

    def test_reuse_requires_every_match_and_intact_bytes(self):
        mod = self.tool("evidence-reuse", "reuse")
        identity = {k: sha256(k.encode()).hexdigest() for k in mod.FIELDS}
        raw = b'{"outcome":"Pass"}'
        args = dict(required=False, permitted=True, validated=True, outcome="Pass",
                    previous=identity, current=identity, receipt=raw, digest=sha256(raw).hexdigest())
        self.assertEqual(mod.reuse(**args), "eligible")
        self.assertEqual(len(identity), 10)
        for key in identity:
            for value in ("", None, "0" * 64):
                self.assertNotEqual(mod.reuse(**{**args, "current": {**identity, key: value}}), "eligible")
            missing = {k: v for k, v in identity.items() if k != key}
            self.assertNotEqual(mod.reuse(**{**args, "previous": missing, "current": missing}), "eligible")
        for change in [dict(required=True), dict(required=None), dict(permitted=False), dict(validated=False),
                       dict(permitted=1), dict(receipt=b""), dict(receipt=raw+b" "), dict(digest=""),
                       dict(outcome="Inconclusive"), dict(outcome="Fail"), dict(outcome="ToolFailure")]:
            self.assertNotEqual(mod.reuse(**{**args, **change}), "eligible")

    def test_phase_totals_keep_missing_distinct_from_zero(self):
        mod = self.tool("context-budgeting", "budget")
        rows = [(phase, 10, 1) for phase in mod.STAGES]
        self.assertEqual(mod.totals(rows), (40, 4))
        self.assertEqual(mod.totals(rows[1:]), (None, None))
        self.assertEqual(mod.totals(rows * 2), (None, None))
        self.assertEqual(mod.totals(rows[1:]+[(rows[0][0], None, 0)]), (None, 3))
        self.assertEqual(mod.totals(rows[1:]+[(rows[0][0], 0, -1)]), (30, None))
        self.assertEqual(mod.totals(rows[1:]+[(rows[0][0], True, float("nan"))]), (None, None))
        self.assertEqual(mod.paired([((100, 5), (80, 3)), ((20, 1), (10, 3))]), (35, 0))
        self.assertEqual(mod.paired([((0, 5), (0, 4))]), (None, -1))
        self.assertEqual(mod.paired([]), (None, None))
        self.assertEqual(mod.paired([((10, None), (9, 4)), ((10, 1), (None, 1))]), (None, None))

    def test_budget_template_has_one_row_per_stage_and_view(self):
        folder = self.dest / "context-budgeting"
        mod = self.tool("context-budgeting", "budget")
        with (folder / "assets/stage-budget.csv").open(newline="") as f:
            rows = list(csv.DictReader(f))
        actual = [(r["Pair"], r["View"], r["Stage"]) for r in rows]
        expected = list(product(map(str, range(1, 7)), ["Brief", "Full packet"], mod.STAGES))
        self.assertCountEqual(actual, expected)
        with (folder / "assets/brief-trial.csv").open(newline="") as f:
            pairs = list(csv.DictReader(f))
        self.assertEqual(len(pairs), 12)
        key = ("Pair", "View", "Language", "Order", "Change")
        self.assertEqual({tuple(r[k] for k in key) for r in rows},
                         {tuple(r[k] for k in key) for r in pairs})
        for language in ("C#", "F#"):
            self.assertEqual({r["View"] for r in pairs if r["Language"] == language and r["Order"] == "1"},
                             {"Brief", "Full packet"})
