import os
from flask import Flask, render_template

app = Flask(__name__)

# Fetch from environment, fallback to '#' if not set to prevent broken links
STREAMLIT_APP_URL = os.environ.get("STREAMLIT_APP_URL", "#")

@app.route('/')
def home():
    return render_template('index.html', app_url=STREAMLIT_APP_URL)

if __name__ == '__main__':
    app.run(debug=True, port=5002)

