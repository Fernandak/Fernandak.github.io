import json
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.error import HTTPError
from unittest.mock import Mock
from rag import LocalModel, retrieve, normalize, validate_answer, evaluate


class Stub(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/v1/embeddings":
            result = {"data": [{"index": i, "embedding": [1, 0] if "price" in t else [0, 1]}
                               for i,t in reversed(list(enumerate(data["input"])))]}
        elif self.path == "/v1/chat/completions":
            user = json.loads(data["messages"][1]["content"])
            result = {"choices":[{"message":{"content":json.dumps({
                "answer":"synthetic fixture","sources":[user["evidence"][0]["id"]],"abstained":False})}}]}
        else:
            self.send_error(404)
            return
        body = json.dumps(result).encode()
        self.send_response(200)
        self.send_header("Content-Type","application/json")
        self.send_header("Content-Length",str(len(body)))
        self.end_headers()
        self.wfile.write(body)


class LocalRagTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1",0), Stub)
        cls.thread = threading.Thread(target=cls.server.serve_forever,daemon=True)
        cls.thread.start()
        cls.base = "http://127.0.0.1:" + str(cls.server.server_port)

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()
        cls.thread.join()

    def test_loopback_only(self):
        for url in ("http://localhost:1234","https://127.0.0.1:1234","http://example.com:1234",
                    "http://127.0.0.1:1234/other","http://x@127.0.0.1:1234","http://127.0.0.1:1234?key=x"):
            with self.subTest(url=url), self.assertRaises(ValueError):
                LocalModel(url,"embed","chat")

    def test_real_loopback_http_contract(self):
        model = LocalModel(self.base,"fixture-embed","fixture-chat")
        docs = [{"id":"a","text":"price"}, {"id":"b","text":"stock"},{"id":"c","text":"access"}]
        dataset = {"documents":docs,"queries":[{"id":"q","text":"price","relevant":["a"]}]}
        result = evaluate(model,dataset)
        self.assertEqual(result["recall@3"],1)
        self.assertEqual(result["mrr@3"],1)
        self.assertEqual(result["queries"][0]["response"]["sources"],["a"])
        self.assertEqual(model.answer("anything",[])["abstained"],True)

    def test_bounded_timeout_and_no_automatic_retry(self):
        self.assertEqual(LocalModel(self.base, "embed", "chat").timeout_seconds, 60)
        for timeout in (0, -1, 301, True, 2.5):
            with self.subTest(timeout=timeout), self.assertRaises(ValueError):
                LocalModel(self.base, "embed", "chat", timeout)
        model = LocalModel(self.base, "embed", "chat", 180)
        model.opener.open = Mock(side_effect=TimeoutError("fixture"))
        with self.assertRaisesRegex(TimeoutError, r"/v1/chat/completions exceeded 180s; no retry"):
            model.answer("fixture", [{"id":"a", "text":"synthetic"}])
        model.opener.open.assert_called_once()
        self.assertEqual(model.opener.open.call_args.kwargs["timeout"], 180)

    def test_deterministic_rank_and_invalid_vectors(self):
        docs = [{"id":"b"},{"id":"a"}]
        self.assertEqual([d["id"] for d in retrieve(docs,[[1,0],[1,0]],[1,0],2)],["a","b"])
        for vectors in ([[0,0]],[[1,0],[1]],[[float("nan"),0]],[[True,1]]):
            with self.subTest(vectors=vectors), self.assertRaises(ValueError):
                normalize(vectors)

    def test_unretrieved_duplicate_and_missing_citations_rejected(self):
        for ids in (["unknown"],["a","a"],[]):
            with self.subTest(ids=ids), self.assertRaises(ValueError):
                validate_answer({"answer":"fixture","sources":ids,"abstained":False},{"a"})
        with self.assertRaises(ValueError):
            validate_answer({"answer":"unsupported","sources":[],"abstained":True},{"a"})
        self.assertTrue(validate_answer({"answer":"","sources":[],"abstained":True},{"a"})["abstained"])


if __name__ == "__main__":
    unittest.main()
