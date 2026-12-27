"""Проверка без сети и кредитов: настоящий SDK против локального сервера.

  python3 -m unittest discover -s videos/runway
"""
import contextlib
import io
import json
import os
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
from unittest import mock

import klip
from runwayml.lib import polling

ID = "17f20503-6c24-4c16-946b-35dbbce2af2f"


class Runway(BaseHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def antwort(self, daten, code=200, typ="application/json"):
        roh = daten if isinstance(daten, bytes) else json.dumps(daten).encode()
        self.send_response(code)
        self.send_header("Content-Type", typ)
        self.send_header("Content-Length", str(len(roh)))
        self.end_headers()
        self.wfile.write(roh)

    def do_POST(self):
        s = self.server
        roh = self.rfile.read(int(self.headers["Content-Length"]))
        s.posts.append((self.path, roh))
        if self.path == "/v1/uploads":
            self.antwort({"uploadUrl": s.url + "/s3", "fields": {"key": "x"}, "runwayUri": "runway://bild"})
        elif self.path == "/s3":
            self.antwort(b"", 204)
        elif s.kaputt:
            self.antwort({"error": "kaputt"}, 500)
        else:
            self.antwort({"id": ID})

    def do_GET(self):
        s = self.server
        if self.path == "/klip.mp4":
            return self.antwort(b"video", typ="video/mp4")
        basis = {"id": ID, "createdAt": "2026-12-27T00:00:00Z", "cost": {"credits": 0}}
        if s.fehler:
            self.antwort({**basis, "status": "FAILED", "failure": "abgelehnt", "failureCode": "SAFETY.INPUT.TEXT"})
        else:
            self.antwort({**basis, "status": "SUCCEEDED", "output": [s.url + "/klip.mp4"]})


class KlipTest(unittest.TestCase):
    def setUp(self):
        self.s = HTTPServer(("127.0.0.1", 0), Runway)
        self.s.url = f"http://127.0.0.1:{self.s.server_port}"
        self.s.posts, self.s.fehler, self.s.kaputt = [], False, False
        threading.Thread(target=self.s.serve_forever, daemon=True).start()
        self.addCleanup(self.s.server_close)
        self.addCleanup(self.s.shutdown)
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = Path(tmp.name)
        self.aus = self.dir / "neu" / "k.mp4"
        env = {"RUNWAYML_API_SECRET": "key_test", "RUNWAYML_BASE_URL": self.s.url, "NO_PROXY": "127.0.0.1"}
        for m in (mock.patch.dict(os.environ, env), mock.patch.multiple(polling, POLL_TIME=0, POLL_JITTER=0)):
            m.start()
            self.addCleanup(m.stop)

    def lauf(self, *args):
        self.text = io.StringIO()
        with contextlib.redirect_stdout(self.text), contextlib.redirect_stderr(self.text):
            return klip.main([*args, "--aus", str(self.aus)])

    def test_ohne_start_nichts_senden(self):
        self.assertEqual(self.lauf("Oma"), 0)
        self.assertIn("48 кредитов", self.text.getvalue())
        self.assertEqual(self.s.posts, [])

    def test_text(self):
        self.assertEqual(self.lauf("Oma", "--start"), 0, self.text.getvalue())
        self.assertEqual(self.aus.read_bytes(), b"video")
        (pfad, roh), = self.s.posts
        self.assertEqual(pfad, "/v1/text_to_video")
        self.assertEqual(json.loads(roh), {"model": "gen4.5", "promptText": "Oma", "duration": 4, "ratio": "720:1280"})

    def test_bild(self):
        bild = self.dir / "b.png"
        bild.write_bytes(b"\x89PNG")
        self.assertEqual(self.lauf("Zoom", "--bild", str(bild), "--modell", "gen4_turbo", "--start"), 0, self.text.getvalue())
        self.assertEqual([p for p, _ in self.s.posts], ["/v1/uploads", "/s3", "/v1/image_to_video"])
        self.assertEqual(json.loads(self.s.posts[-1][1])["promptImage"], "runway://bild")

    def test_veo_ohne_ton(self):
        self.lauf("Oma", "--modell", "veo3.1_fast", "--start")
        self.assertIs(json.loads(self.s.posts[0][1])["audio"], False)

    def test_fehler(self):
        self.s.fehler = True
        self.assertEqual(self.lauf("Oma", "--start"), 1)
        self.assertIn("SAFETY.INPUT.TEXT", self.text.getvalue())
        self.assertFalse(self.aus.exists())

    def test_kein_zweiter_versuch(self):
        self.s.kaputt = True
        self.assertEqual(self.lauf("Oma", "--start"), 1)
        self.assertEqual(len(self.s.posts), 1)

    def test_task_abholen(self):
        self.assertEqual(self.lauf("--task", ID), 0, self.text.getvalue())
        self.assertEqual(self.s.posts, [])
        self.assertTrue(self.aus.exists())

    def test_falsche_eingaben(self):
        for args in (["Oma", "--modell", "gen4_turbo"], ["Oma", "--ton"], ["Oma", "--sek", "11"], ["x" * 1001], []):
            with self.assertRaises(SystemExit):
                self.lauf(*args)


if __name__ == "__main__":
    unittest.main()
