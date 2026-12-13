from flask import Flask, render_template, request
import urllib.request
import json
from urllib.parse import quote

app = Flask(__name__)
def fetch(url):
    with urllib.request.urlopen(url) as r:
        return json.loads(r.read().decode())

@app.route('/')
def index():
    return render_template("index.html")
@app.route("/getweather", methods=['POST'])
def weather():
    city = request.form.get("city", "").strip()
    if not city:
        return render_template("index.html)", error="Enter city name")
    try:
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={quote(city)}&count=1"
        places = fetch(url).get("results", [])
        if not places :
            return render_template ("index.html", error="City not found")
        place = places[0]
        lat, lon = place["latitude"], place["logitude"]

        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true"
        weather = fetch(url)["current_weather"]

        data = {
            "location": place['name'],
            "country_code": place.get("country_code", "N/A"),
            "temp": str(weather["temperature"]+ "Celcius")
        }
        return render_template("index.html", data=data)
    except Exception as e:
        print(e)
        return render_template("index.html", error="Something went wrong")
if  __name__ == "__main__":
    app.run(debug=True, port=8080)

 