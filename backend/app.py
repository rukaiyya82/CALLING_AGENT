from flask import Flask, request, render_template
import pandas as pd
from voice.caller_linphone import make_call
import os
import threading

app = Flask(__name__)
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), "uploads")
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def call_numbers_from_excel(filepath):
    """Read Excel and call numbers one by one in a separate thread"""
    df = pd.read_excel(filepath)
    for number in df['phone_number']:
        make_call(str(number), duration=20)  # 20 seconds per call

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        file = request.files.get("file")
        if file:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            # Run calling in a separate thread to avoid freezing Flask
            threading.Thread(target=call_numbers_from_excel, args=(filepath,)).start()
            return render_template("index.html", message="✅ Calls started! Check console for progress.")
    return render_template("index.html", message=None)

if __name__ == "__main__":
    app.run(debug=True)