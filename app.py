from flask import Flask, request, jsonify, send_from_directory
import random

app = Flask(__name__, static_folder=".")

roads = ["Road A","Road B","Road C","Road D"]

@app.route("/")
def home():
    return send_from_directory(".", "index.html")


@app.route("/getTraffic", methods=["POST"])
def get_traffic():

    city = request.json["city"]

    # -------- MOCK TRAFFIC ----------
    traffic_levels = ["LOW 🟢","MEDIUM 🟡","HIGH 🔴"]
    traffic = random.choice(traffic_levels)

    # -------- MOCK AMBULANCE DETECTION ----------
    ambulance_detected = random.choice([True, False])

    if ambulance_detected:
        active_road = random.choice(roads)
        msg = f"""
🚦 Traffic Level: {traffic}<br>
🚑 Ambulance detected on <b>{active_road}</b><br>
✅ Signal turned GREEN for emergency
"""
    else:
        msg = f"""
🚦 Traffic Level: {traffic}<br>
🚑 No ambulance detected<br>
🟢 Normal traffic mode running
"""

    return jsonify({"result": msg})


app.run(debug=True)
