from flask import Flask, request, jsonify
import numpy as np

app = Flask(__name__)

@app.route("/similarity", methods=["POST"])
def similarity():
    data = request.json
    arr1 = np.array(data["arr1"])
    arr2 = np.array(data["arr2"])

    cos = np.dot(arr1, arr2) / (np.linalg.norm(arr1) * np.linalg.norm(arr2))

    return jsonify({"similarity": float(cos)})

@app.route("/")
def index():
    return "Similarity API is running"
