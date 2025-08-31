from flask import Flask

app = Flask(__name__)

@app.get("/")
def index():
    return """
    <!doctype html><meta charset='utf-8'><title>PiDog Hub</title>
    <style>
      body{font-family:system-ui;margin:16px}
      h1{margin:0 0 10px}
      a,button{font-size:16px;padding:10px 14px;border:1px solid #bbb;border-radius:12px;text-decoration:none;display:inline-block}
    </style>
    <h1>🐶 PiDog Hub</h1>
    <p>This is your starter page. Wi-Fi & buttons coming next.</p>
    <p><a href="/wifi" onclick="return false;">📶 Wi-Fi (coming soon)</a></p>
    """

if __name__ == "__main__":
    # bind only to localhost for kiosk use
    app.run(host="127.0.0.1", port=5000, debug=False)
