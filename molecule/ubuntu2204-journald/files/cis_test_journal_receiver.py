"""Test-only HTTPS receiver for systemd-journal-upload.

Molecule runs this on the test VM so that systemd-journal-upload has a log
server to talk to. Without one the service cannot resolve or reach the URL,
exits with an error and stays failed.

What it does:
  1. Listens on 127.0.0.1:19532 with TLS, using the key and certificate given
     on the command line.
  2. Accepts "POST /upload" from systemd-journal-upload. The body is sent in
     chunks (HTTP chunked transfer encoding).
  3. Appends one line with the number of bytes in each chunk to a file, so
     the test can check that data arrived.
  4. Answers 200 when the request ends.

It does not keep the journal data. It is not part of the role.

Usage: cis_test_journal_receiver.py KEY_FILE CERT_FILE COUNT_FILE
"""
import http.server
import ssl
import sys

KEY_FILE, CERT_FILE, COUNT_FILE = sys.argv[1:4]


class Receiver(http.server.BaseHTTPRequestHandler):
    # HTTP/1.1 is needed for chunked bodies and for "Expect: 100-continue".
    protocol_version = "HTTP/1.1"

    def count(self, size):
        with open(COUNT_FILE, "a", encoding="utf-8") as handle:
            handle.write(f"{size}\n")

    def do_POST(self):  # pylint: disable=invalid-name
        """Read the whole body, counting the bytes of each chunk."""
        if self.headers.get("Transfer-Encoding", "").lower() == "chunked":
            while True:
                size_line = self.rfile.readline()
                if not size_line:
                    break
                size = int(size_line.split(b";")[0].strip() or b"0", 16)
                if size == 0:
                    self.rfile.readline()
                    break
                self.rfile.read(size)
                self.rfile.read(2)
                self.count(size)
        else:
            size = int(self.headers.get("Content-Length", 0))
            self.rfile.read(size)
            self.count(size)
        self.send_response(200)
        self.send_header("Content-Length", "0")
        self.end_headers()


server = http.server.ThreadingHTTPServer(("127.0.0.1", 19532), Receiver)
context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
context.load_cert_chain(CERT_FILE, KEY_FILE)
server.socket = context.wrap_socket(server.socket, server_side=True)
server.serve_forever()
