from flask import Flask, render_template, request, jsonify
from automation import run_automation

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/run-automation', methods=['POST'])
def run_automation_endpoint():
    data = request.json
    email = data.get('email')
    password = data.get('password')
    location = data.get('location')

    if not email or not password or not location:
        return jsonify({"status": "error", "message": "Email, password, and location are required."}), 400

    result = run_automation(email, password, location)
    return jsonify(result)

if __name__ == '__main__':
    app.run(debug=True)
