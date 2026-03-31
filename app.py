from flask import Flask, render_template, request
import requests

app = Flask(__name__)

import os
API_KEY = os.environ.get("API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    weather = None
    forecast = []
    city = None

    if request.method == "POST":
        city = request.form.get("city")

    if city:
        # Current weather
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        res = requests.get(url).json()

        if res.get("main"):
            weather = {
                "city": res["name"],
                "temp": res["main"]["temp"],
                "desc": res["weather"][0]["description"],
                "icon": res["weather"][0]["icon"]
            }

        # Forecast
        url2 = f"http://api.openweathermap.org/data/2.5/forecast?q={city}&appid={API_KEY}&units=metric"
        res2 = requests.get(url2).json()

        if res2.get("list"):
            for i in range(0, 40, 8):
                forecast.append({
                    "temp": res2["list"][i]["main"]["temp"],
                    "icon": res2["list"][i]["weather"][0]["icon"]
                })

    return render_template("index.html", weather=weather, forecast=forecast)


@app.route("/location")
def location():
    lat = request.args.get("lat")
    lon = request.args.get("lon")

    weather = None

    url = f"http://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={API_KEY}&units=metric"
    res = requests.get(url).json()

    if res.get("main"):
        weather = {
            "city": res["name"],
            "temp": res["main"]["temp"],
            "desc": res["weather"][0]["description"],
            "icon": res["weather"][0]["icon"]
        }

    return render_template("index.html", weather=weather, forecast=[])


if __name__ == "__main__":
    app.run(debug=True)