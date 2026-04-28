from flask import Flask, request, jsonify
from src.detect import predict_threat

app = Flask(__name__)

@app.route("/detect", methods=["POST"])
def detect():
    data = request.json
    
    result = predict_threat(data)
    
    return jsonify({
        "status": result
    })

if __name__ == "__main__":
    app.run(debug=True)