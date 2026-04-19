from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/data", methods=["POST"])
def receive_data():
    data = request.get_json()
    
    temperature = data.get("temperature")
    humidity = data.get("humidity")

    print(f"Received -> Temp: {temperature}, Humidity: {humidity}")

    return jsonify({"status": "received"})


if __name__ == "__main__":
    app.run(debug=True)