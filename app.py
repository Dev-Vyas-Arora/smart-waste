from flask import Flask, render_template, request, jsonify
import csv
import subprocess
import os
import platform

app = Flask(__name__)

CSV_FILE = "houses.csv"
OUTPUT_FILE = "output.txt"

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/consumer")
def consumer():
    return render_template("consumer.html")

@app.route("/collector")
def collector():
    return render_template("collector.html")

@app.route("/get_houses")
def get_houses():
    houses = []
    with open(CSV_FILE, newline='') as file:
        reader = csv.DictReader(file)
        for row in reader:
            if row['house_id'] == '0':
                continue
            houses.append(row)
    return jsonify(houses)

@app.route("/mark_ready/<int:house_id>", methods=["POST"])
def mark_ready(house_id):
    rows = []
    with open(CSV_FILE, newline='') as file:
        reader = csv.reader(file)
        rows = list(reader)

    for i in range(1, len(rows)):
        if int(rows[i][0]) == house_id:
            rows[i][4] = "True"

    with open(CSV_FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(rows)

    return jsonify({"status": "marked ready"})

@app.route("/run_route")
def run_route():
    exe_name = "algorithm.exe" if platform.system() == "Windows" else "algorithm"
    subprocess.run(["g++", "algorithm.cpp", "-o", exe_name])
    subprocess.run([f"./{exe_name}"] if platform.system() != "Windows" else [exe_name])

    if not os.path.exists(OUTPUT_FILE):
        return jsonify({"error": "Output file not found."})

    with open(OUTPUT_FILE, 'r') as file:
        first_line = file.readline().strip()
        split_parts = first_line.split('->')

    coordinates = []
    with open(CSV_FILE, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        house_dict = {
            row['house_name'].strip(): (float(row['latitude']), float(row['longitude']))
            for row in reader
        }

    for part in split_parts:
        part = part.strip()
        if part in house_dict:
            coordinates.append(house_dict[part])

    if not coordinates:
        return jsonify({"error": "No coordinates found."})

    
    start_lat, start_lng = coordinates[0]
    end_lat, end_lng = coordinates[-1]
    via_coords = coordinates[1:-1][::max(len(coordinates) // 5, 1)]
    waypoints = "/".join([f"{lat},{lng}" for lat, lng in via_coords])
    maps_url = f"https://www.google.com/maps/dir/{start_lat},{start_lng}/{waypoints}/{end_lat},{end_lng}"

    return jsonify({
        "route": first_line,
        "maps_url": maps_url
    })

@app.route("/reset_houses", methods=["POST"])
def reset_houses():
    rows = []
    with open(CSV_FILE, newline='') as file:
        reader = csv.reader(file)
        rows = list(reader)

    for i in range(1, len(rows)):
        rows[i][4] = "False"  

    with open(CSV_FILE, 'w', newline='') as file:
        writer = csv.writer(file)
        writer.writerows(rows)
    
    with open(OUTPUT_FILE, 'w') as f:
        f.write("No houses available\n")

    return jsonify({"status": "All houses reset to not ready."})

if __name__ == "__main__":
    app.run(debug=True)
