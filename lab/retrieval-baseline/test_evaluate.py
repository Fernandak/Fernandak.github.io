import json
from pathlib import Path
import unittest
from evaluate import tokens, rank, metrics, validate, evaluate

DATA = json.loads(Path(__file__).with_name("dataset.json").read_text(encoding="utf-8"))

class RetrievalTests(unittest.TestCase):
    def test_accent_normalization(self):
        self.assertEqual(tokens("AUTORIZAÇÃO"), ["autorizacao"])
    def test_tie_break_and_empty(self):
        docs = [{"id":"b","text":"stock"},{"id":"a","text":"stock"}]
        for method in ("overlap","tfidf"):
            self.assertEqual(rank(docs,"stock",method),["a","b"])
            self.assertEqual(rank(docs,"unmatchedterm",method),[])
            self.assertEqual(rank(docs,"",method),[])
    def test_metrics(self):
        self.assertEqual(metrics(["z","a","b"],{"a","b"}),{"recall":1.0,"mrr":0.5})
        self.assertEqual(metrics(["z"],{"a"}),{"recall":0.0,"mrr":0.0})
    def test_invalid_relevance(self):
        bad={"documents":[{"id":"a","text":"a"}],"queries":[{"id":"q","lang":"en","text":"a","relevant":["x"]}]}
        with self.assertRaises(ValueError):
            validate(bad)
    def test_reproducible_fixture_report(self):
        self.assertEqual(evaluate(DATA),evaluate(DATA))
        report=evaluate(DATA)
        self.assertEqual((report["fixture_documents"],report["fixture_queries"]),(8,8))
        for method in ("overlap","tfidf"):
            self.assertEqual(len(report["results"][method]["queries"]),8)
            for metric in ("recall@3","mrr@3"):
                self.assertGreaterEqual(report["results"][method][metric],0)
                self.assertLessEqual(report["results"][method][metric],1)

if __name__ == "__main__":
    unittest.main()
