import json, os, requests

API = ("https://api.github.com/repos/thanglequoc/vietnamese-provinces-database/"
       "contents/dataset-generation-scripts/resources/gis/geojson_11Mar2026/"
       "12_tinh_bac_ninh/wards")

files = [f for f in requests.get(API, timeout=30).json()
         if f["name"].endswith(".geojson")]

features = []
for f in files:
    gj = requests.get(f["download_url"], timeout=30).json()
    for ft in gj["features"]:
        ft.setdefault("properties", {})
        ft["properties"].setdefault("ten_file", f["name"].replace(".geojson", ""))
        features.append(ft)

os.makedirs("data", exist_ok=True)
with open("data/tinh.geojson", "w", encoding="utf-8") as out:
    json.dump({"type": "FeatureCollection", "features": features},
              out, ensure_ascii=False)

print("Đã gộp", len(features), "xã/phường")