import socket
import threading
import unittest

from tools.board.server import HOST, Server, bind_board


class BoardStartup(unittest.TestCase):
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
