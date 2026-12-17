from flask import Flask, render_template, request, jsonify, Response
import time
import os
import socket

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 25 * 1024 * 1024


@app.after_request
def disable_cache(response):
    response.headers["Cache-Control"] = "no-store, no-cache, must-revalidate, max-age=0"
    response.headers["Pragma"] = "no-cache"
    response.headers["Expires"] = "0"
    return response

# Keep the sample smaller so continuous monitoring updates quickly.
TEST_DATA = os.urandom(4 * 1024 * 1024)


def get_server_ip():
    probe_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        probe_socket.connect(("8.8.8.8", 80))
        return probe_socket.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        probe_socket.close()

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/server-info')
def server_info():
    return jsonify({
        "server_ip": get_server_ip(),
        "server_name": socket.gethostname()
    })

# Download test
@app.route('/download')
def download():
    return Response(
        TEST_DATA,
        mimetype='application/octet-stream',
        headers={
            "Content-Disposition": "attachment; filename=test.bin"
        }
    )

# Upload test
@app.route('/upload', methods=['POST'])
def upload():
    start = time.time()

    size = 0

    while True:
        chunk = request.stream.read(1024 * 1024)
        if not chunk:
            break
        size += len(chunk)

    elapsed = time.time() - start

    return jsonify({
        "received_bytes": size,
        "time": elapsed
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
