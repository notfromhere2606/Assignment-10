import json
from flask import Flask, jsonify

app = Flask(__name__)

def load_airport_data():
    try:
        with open('airports.json', 'r', encoding='utf-8') as file:
            return json.load(file)
    except FileNotFoundError:
        print("Error: airports.json not found.")
        return []

airports = load_airport_data()

@app.route('/airport/<string:icao>', methods=['GET'])
def get_airport_info(icao):
    icao_code = icao.upper()

    airport = next((item for item in airports if item["ident"] == icao_code), None)

    if airport:
        response = {
            "icao": airport.get("ident"),
            "name": airport.get("name"),
            "city": airport.get("municipality"),
            "country": airport.get("iso_country")
        }
        return jsonify(response), 200
    else:
        return jsonify({"message": "Airport not found"}), 404

if __name__ == '__main__':
    app.run(port=5000)