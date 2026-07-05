from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "🚀 Containerized DevSecOps Lab is officially live!"

if __name__ == '__main__':
    # Listen on all interfaces inside the container
    app.run(host='0.0.0.0', port=5000,debug=true)
