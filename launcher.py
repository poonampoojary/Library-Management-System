import threading
import time
import webbrowser
import os
from library import app # type: ignore

def open_browser():
    # Only open browser on the first start, not when reloader refreshes
    if os.environ.get('WERKZEUG_RUN_MAIN') != 'true':
        time.sleep(2)
        print("\n[INFO] Starting Library Management System...")
        print("[INFO] Opening Role Selection at http://127.0.0.1:5000/\n")
        webbrowser.open("http://127.0.0.1:5000/")
if __name__ == "__main__":
    threading.Thread(target=open_browser).start()
    app.run(debug=True, use_reloader=True)
