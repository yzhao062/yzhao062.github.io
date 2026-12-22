import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from focus_queries import artifacts, check, plan


class FocusTests(unittest.TestCase):
    def test_inventory_and_questions(self):
        rows = list(plan())
        queries = [q for _, q in rows]
        self.assertEqual(len(set(queries)), len(queries))
        for name, keys in artifacts():
            self.assertIn(name, dict(rows))
            for key in keys:
                self.assertIn(f'"{key}"', queries)
        for q in ['"10.1145/3806096.3844816"', '"10.2139/ssrn.7797978"',
                  '"2612.27320"', '"Yue Zhao" "AI agents" "delegation"',
                  '"Yue Zhao" "AI agents" "underwriting"']:
            self.assertIn(q, queries)
        for focus, start in [
            ("Authority and Delegation", '"Yue Zhao" "AI agent" "delegation" -site:'),
            ("Authority and Delegation", '"Yue Zhao" "University of Southern California"'),
            ("Agent Failures and Audit Trails", '"Yue Zhao" "AI agents" "accountability"'),
            ("Agent Failures and Audit Trails", '"Yue Zhao" "AI agent" "audit trail"'),
        ]:
            self.assertTrue(any(f == focus and q.startswith(start) for f, q in rows), start)

    def test_log(self):
        queries = [q for _, q in plan()]
        log = [json.dumps(dict(query=q, engine="web", **fields))
               for q, fields in zip(queries, [
                   dict(n_results=1), dict(n_results=0), dict(status="blocked", n_results=0), {}
               ])]
        self.assertEqual([state for _, _, state in check(log)][:5],
                         ["hits", "zero", "blocked", "incomplete", "missing"])
        log.append(json.dumps(dict(query=queries[2], engine="web", n_results=3)))
        self.assertEqual(list(check(log))[2][-1], "hits")

    def test_archived_plan(self):
        planned = [("risk", "retired query")]
        self.assertEqual(list(check([], planned)), [("risk", "retired query", "missing")])

    def test_pdf(self):
        import fitz
        from pdf_term_scan import scan

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "references.pdf"
            with fitz.open() as doc:
                doc.new_page().insert_text((40, 40), "Insurable\nAgents 10.2139/ssrn.\n7797978\n"
                                           "agent-\nrisk 2612.27320v1\nPyOD FORTIS 2605.09163 auditable.bench")
                doc.new_page().insert_text((40, 40), "12612.273200 agent-risky agent-auditing\nFortis Healthcare Fortis Inc. fortissimo. This system is auditable.")
                doc.save(path)
            hits = scan(path)
            self.assertTrue({"Insurable Agents", "10.2139/ssrn.7797978", "agent-risk",
                             "2612.27320", "PyOD", "FORTIS", "2605.09163", "auditable.bench"} <= {t for p, t, _ in hits if p == 1})
            self.assertFalse([t for p, t, _ in hits if p == 2])

    def test_pdf_short_names(self):
        import fitz
        from pdf_term_scan import scan

        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "short.pdf"
            with fitz.open() as doc:
                doc.new_page().insert_text((40, 40), "science (Terminal-Bench-Science 0.1 and Frontier-\nPhysics)\nXGBOD")
                doc.new_page().insert_text((40, 40), "frontierphysics FrontierPhysicsX good papers")
                doc.save(path)
            hits = scan(path)
        self.assertEqual({(p, t) for p, t, _ in hits}, {(1, "FrontierPhysics"), (1, "XGBOD")})

    def test_identity_keys_ignore_the_host(self):
        from build_identity_index import candidate_identifiers, identifiers

        for url in ("https://patents.google.com/patent/CN116455723A/en",
                    "https://eureka.patsnap.com/patent/CN116455723B",
                    "https://eureka.patsnap.com/patent-CN116455723B",
                    "https://www.surechembl.org/api/patent/get_patent/CN-116455723-B"):
            self.assertIn("patent:CN116455723", candidate_identifiers(url))
        self.assertIn(("patent", "patent:CN116455723"), identifiers("| Patent | CN116455723A |"))
        self.assertIn("arxiv:2611.28488", candidate_identifiers("https://arxiv.org/html/2611.28488"))

    def test_pdf_line_end_hyphens_in_isolated_mode(self):
        import fitz

        script = Path(__file__).with_name("pdf_term_scan.py")
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "hyphens.pdf"
            with fitz.open() as doc:
                doc.new_page().insert_text((40, 40), "Audit-\nable Agents\nInsur-\nable Agents\nagent-\nrisk")
                doc.new_page().insert_text((40, 40), "well-\nknown TrustLLM and Trust-\nLLM")
                doc.save(path)
            out = subprocess.run([sys.executable, "-I", str(script), str(path)],
                                 check=True, capture_output=True, text=True).stdout
        for hit in ("p1 [Auditable Agents]", "p1 [Insurable Agents]", "p1 [agent-risk]"):
            self.assertIn(hit, out)
        self.assertEqual(out.count("p2 [TrustLLM]"), 2)


if __name__ == "__main__":
    unittest.main()
