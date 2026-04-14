from flask import Flask, render_template

app = Flask(__name__)

cities = [
    {"name": "Toshkent",   "population": 2800000, "area": 335,  "region": "Markaz"},
    {"name": "Samarqand",  "population": 550000,  "area": 120,  "region": "Janub"},
    {"name": "Namangan",   "population": 475000,  "area": 75,   "region": "Shimol"},
    {"name": "Andijon",    "population": 430000,  "area": 60,   "region": "Shimol"},
    {"name": "Buxoro",     "population": 280000,  "area": 90,   "region": "Janub"},
    {"name": "Nukus",      "population": 310000,  "area": 110,  "region": "G'arb"},
]

@app.route('/cities')
def cities_page():
    # zichlik qo‘shamiz
    for c in cities:
        c["density"] = int(c["population"] / c["area"])

    # eng katta aholi
    max_city = max(cities, key=lambda x: x["population"])

    return render_template(
        'cities.html',
        cities=cities,
        max_city=max_city
    )

if __name__ == "__main__":
    app.run(debug=True)
