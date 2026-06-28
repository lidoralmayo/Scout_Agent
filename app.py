import json
import argparse
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from urllib.parse import urlparse

from main import build_report
from dotenv import load_dotenv

PORT = 8000


class ChatRequestHandler(SimpleHTTPRequestHandler):
    def do_POST(self):
        parsed_path = urlparse(self.path)
        if parsed_path.path != '/api/recommend':
            self.send_error(404, 'Not Found')
            return

        content_length = int(self.headers.get('Content-Length', 0))
        body = self.rfile.read(content_length).decode('utf-8')
        try:
            data = json.loads(body)
        except json.JSONDecodeError:
            self.send_error(400, 'Invalid JSON')
            return

        position = data.get('position', 'winger')
        play_style = data.get('style', 'fast and technical')
        budget = data.get('budget', '$5M')
        player_name = data.get('player_name')
        player_table_file = data.get('player_table', 'kl.csv')

        try:
            report = build_report(position, play_style, budget, player_table_file, player_name=player_name)
            response = {
                'status': 'ok',
                'report': report,
            }
            response_data = json.dumps(response, ensure_ascii=False).encode('utf-8')
            self.send_response(200)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(response_data)))
            self.end_headers()
            self.wfile.write(response_data)
        except Exception as e:
            error_message = json.dumps({'status': 'error', 'message': str(e)}, ensure_ascii=False).encode('utf-8')
            self.send_response(500)
            self.send_header('Content-Type', 'application/json; charset=utf-8')
            self.send_header('Content-Length', str(len(error_message)))
            self.end_headers()
            self.wfile.write(error_message)

    def log_message(self, format, *args):
        return


if __name__ == '__main__':
    load_dotenv()
    parser = argparse.ArgumentParser(description='Serve the football scout chat UI locally.')
    parser.add_argument('--port', type=int, default=PORT, help='Port to run the local server on')
    args = parser.parse_args()
    server_address = ('', args.port)
    handler_class = ChatRequestHandler
    httpd = HTTPServer(server_address, handler_class)
    print(f'Local server running at http://localhost:{args.port}/')
    print(f'Chat is at http://localhost:{args.port}/football_chat_ui.html')
    print('Open football_chat_ui.html in your browser to use the chat interface.')
    httpd.serve_forever()
