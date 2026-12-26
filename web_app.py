"""Serve a browser interface for the rule-based chatbot."""

import json
import mimetypes
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from chatbot import get_response, is_exit_message


HOST = "127.0.0.1"
PORT = 8002
PROJECT_FOLDER = Path(__file__).parent
WEB_FILES = {
    "/": "index.html",
    "/chatbot.js": "chatbot.js",
    "/styles.css": "styles.css",
}


class ChatbotRequestHandler(BaseHTTPRequestHandler):
    """Serve the web page and process chatbot messages."""

    def send_json(self, data, status=200):
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", "0"))
        if length > 4096:
            raise ValueError("Request body is too large.")
        raw_body = self.rfile.read(length)
        return json.loads(raw_body.decode("utf-8"))

    def do_GET(self):
        """Serve the chat page's known files."""
        file_name = WEB_FILES.get(self.path)
        if file_name is None:
            self.send_error(404, "Page not found.")
            return

        file_path = PROJECT_FOLDER / file_name
        body = file_path.read_bytes()
        content_type = mimetypes.guess_type(file_name)[0] or "application/octet-stream"
        self.send_response(200)
        self.send_header("Content-Type", f"{content_type}; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        """Respond to one user message."""
        if self.path != "/api/message":
            self.send_json({"error": "API endpoint not found."}, status=404)
            return

        try:
            data = self.read_json()
        except (ValueError, UnicodeDecodeError, json.JSONDecodeError):
            self.send_json({"error": "Please send valid JSON data."}, status=400)
            return

        if not isinstance(data, dict):
            self.send_json({"error": "Request data must be a JSON object."}, status=400)
            return

        user_message = data.get("message")
        if not isinstance(user_message, str) or not user_message.strip():
            self.send_json({"error": "Please enter a message."}, status=400)
            return

        reply = get_response(user_message)
        self.send_json(
            {
                "reply": reply,
                "ended": is_exit_message(user_message),
            }
        )


def main():
    """Start the local browser app."""
    server = ThreadingHTTPServer((HOST, PORT), ChatbotRequestHandler)
    print(f"Basic Chatbot is ready at http://{HOST}:{PORT}")
    print("Press Ctrl+C to stop the server.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping the chatbot server.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
