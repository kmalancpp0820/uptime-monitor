from flask import Flask, jsonify

app = Flask(__name__)

@app.route('/')
def home():
    return jsonify(message='Demo service is running')

@app.route('/health')
def health():
    return jsonify(status='ok')

@app.route('/api/items')
def items():
    return jsonify(items=[{'id': 1, 'name': 'widget'}, {'id': 2, 'name': 'gadget'}])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
