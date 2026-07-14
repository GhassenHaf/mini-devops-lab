from flask import Flask, request
import os

app = Flask(__name__)

@app.route('/')
def hello():
    return "🚀 Containerized DevSecOps Lab is officially live!"

# CRITICAL VULNERABILITY: Taking raw input from a URL and dropping it directly into a system shell
@app.route('/test-exploit')
def vulnerable_route():
    user_input = request.args.get('command', '')
    # Taint Analysis Trigger: Direct string concatenation inside os.system()
    os.system("echo " + user_input)
    return f"Executed command: {user_input}"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
GITHUB_TOKEN="ghp_12345FakeTokenSecretDoNotLeakHere!"
