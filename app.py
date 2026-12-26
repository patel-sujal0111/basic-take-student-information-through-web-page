from flask import Flask, request, jsonify ,render_template

app = Flask(__name__)

latest_location = {}

@app.route('/update-location', methods=['POST'])
def update_location():
    global latest_location
    data = request.get_json()
    if data:
        latest_location = data
        return jsonify({"status": "success"}), 200
    return jsonify({"status": "error"}), 400

@app.route('/get-location', methods=['GET','POST'])
def get_location():
    return jsonify(latest_location), 200
    
@app.route('/', methods=['GET','POST'])
def index():
     return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
