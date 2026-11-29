import zipfile
from pathlib import Path

import requests

months = ["202609", "202610"]

output_folder = Path("data/raw/rides")
output_folder.mkdir(parents=True, exist_ok=True)

for month in months:
    zip_path = output_folder / f"JC-{month}.zip"
    if zip_path.exists():
        print(f"{month}: already downloaded")
        continue

    for ending in [".csv.zip", ".zip"]:
        url = f"https://s3.amazonaws.com/tripdata/JC-{month}-citibike-tripdata{ending}"
        response = requests.get(url, timeout=60)
        if response.status_code == 200:
            break
    response.raise_for_status()

    with open(zip_path, "wb") as file:
        file.write(response.content)

    with zipfile.ZipFile(zip_path) as zip_file:
        csv_names = [
            name for name in zip_file.namelist()
            if name.endswith(".csv") and not name.startswith("__MACOSX")
        ]
        zip_file.extractall(output_folder, members=csv_names)

    print(f"{month}: downloaded {len(csv_names)} CSV file(s)")
