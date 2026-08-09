from flask import Flask, render_template, request
import pandas as pd

app = Flask(__name__)

data = pd.read_csv("crop_data.csv")

season_map = {
    "Summer": 0,
    "Monsoon": 1,
    "Winter": 2
}

@app.route("/", methods=["GET", "POST"])
def index():
    crops = []
    result = None

    season = request.form.get("season")
    land = request.form.get("land")
    crop = request.form.get("crop")

    if season and land and season in season_map:
        code = season_map[season]

        filtered = data[
            (data["SeasonCode"] == code) &
            (data["LandType"] == land)
        ]

        if not filtered.empty:
            crops = filtered["Crop"].unique().tolist()

            if crop:
                crop_row = filtered[filtered["Crop"] == crop]
                if not crop_row.empty:
                    row = crop_row.iloc[0]
                    result = {
                        "crop": row["Crop"],
                        "soil": row["Soil"],
                        "water": row["WaterRequirement"],
                        "fertilizer": row["Fertilizer"],
                        "irrigation": row["Irrigation"],
                        "growth": row["GrowthDuration"],
                        "yield": row["ExpectedYield"],
                        "month": row["BestMonth"]
                    }

    return render_template(
        "index.html",
        crops=crops,
        result=result,
        season=season,
        land=land
    )

if __name__ == "__main__":
    app.run(use_reloader=False)
