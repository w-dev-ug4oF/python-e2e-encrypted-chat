"""Blind relay (Episodes 16-17).

The relay routes opaque envelopes between pseudonymous identifiers and
queues them when the recipient is offline. It holds no keys and cannot
read content: it only sees metadata (who talks to whom, when, and how
large the envelope is). This limit is declared, never hidden.
"""
import socket
import threading

from framing import recv_message, send_message


class Relay:
    def __init__(self, host="127.0.0.1", port=0):
        self._server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self._server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        self._server.bind((host, port))
        self._server.listen()
        self.port = self._server.getsockname()[1]
        self._clients = {}          # pseudonymous id -> socket
        self._offline_queue = {}    # pseudonymous id -> [envelopes]
        self._lock = threading.Lock()
        self.metadata_log = []      # metadata only, never content
        self._running = True

    def serve_forever(self):
        while self._running:
            try:
                conn, _ = self._server.accept()
            except OSError:
                break
            threading.Thread(target=self._handle, args=(conn,), daemon=True).start()

    def stop(self):
        self._running = False
        self._server.close()

    def _handle(self, conn):
        my_id = None
        try:
            hello = recv_message(conn)
            my_id = hello["id"]
            with self._lock:
                self._clients[my_id] = conn
                queued = self._offline_queue.pop(my_id, [])
            for envelope in queued:  # deliver offline queue (Ep. 17)
                send_message(conn, envelope)
            while True:
                msg = recv_message(conn)
                # msg = {"to": id, "envelope": opaque envelope}
                with self._lock:
                    self.metadata_log.append(
                        {"from": my_id, "to": msg["to"],
                         "size": len(str(msg["envelope"]))}
                    )
                    target = self._clients.get(msg["to"])
                    if target is None:
                        self._offline_queue.setdefault(msg["to"], []).append(msg)
                if target is not None:
                    send_message(target, {"from": my_id, "envelope": msg["envelope"]})
        except (ConnectionError, ValueError, KeyError, OSError):
            pass
        finally:
            if my_id is not None:
                with self._lock:
                    self._clients.pop(my_id, None)
            conn.close()
