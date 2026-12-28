import socket
import tempfile
import threading
import unittest
from pathlib import Path

from tools.board.current import current
from tools.board.server import HOST, Server, bind_board


class BoardLive(unittest.TestCase):
    def test_port_taken_without_response(self):
        with socket.socket() as busy:
            busy.bind((HOST, 0))
            busy.listen()
            port = busy.getsockname()[1]
            server, chosen = bind_board([port])
            with server:
                self.assertNotEqual(chosen, port)
                self.assertEqual(chosen, server.server_port)

    def test_reuse_running_board(self):
        with Server((HOST, 0)) as server:
            thread = threading.Thread(target=server.serve_forever)
            thread.start()
            try:
                port = server.server_port
                self.assertEqual(bind_board([port]), (None, port))
            finally:
                server.shutdown()
                thread.join()

    def test_owner_lifetime_and_expiry(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            folder = root / ".live"
            with Server((HOST, 0), folder=root) as server:
                self.assertEqual(server.live("/start", "a"), 204)
                self.assertEqual(server.live("/live", "a", b"first"), 204)
                frame, = current(folder)
                self.assertEqual(server.live("/start", "b"), 409)
                self.assertEqual(server.live("/stop", "b"), 409)
                self.assertEqual(server.live("/live", "b", b"wrong"), 409)
                self.assertEqual(frame.read_bytes(), b"first")
                self.assertEqual(server.live("/live", "a", b"second"), 204)
                self.assertEqual(frame.read_bytes(), b"second")
                self.assertEqual(server.live("/ping", "a"), 204)
                self.assertEqual(server.live("/stop", "a"), 204)
                self.assertFalse(frame.exists())
                self.assertEqual(server.live("/live", "a", b"late"), 409)
                server.live("/start", "b")
                server.live("/live", "b", b"frame")
                server.deadline = 0
                server.service_actions()
                self.assertFalse(current(folder))
