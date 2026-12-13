import csv
import json
 
 
def load_config(config_path):
    with open(config_path, "r", encoding="utf-8") as file:
        return json.load(file)
 
 
def read_urls(input_file, url_column):
    with open(input_file, "r", encoding="utf-8-sig") as file:
        reader = csv.DictReader(file)
 
        if url_column not in (reader.fieldnames or []):
            raise ValueError(f"Missing column: {url_column}")
 
        return [
            row[url_column]
            for row in reader
            if row.get(url_column)
        ]
 
 
def save_json(data, output_file):
    with open(output_file, "w", encoding="utf-8") as file:
        json.dump(
            data,
            file,
            indent=4,
            ensure_ascii=False
        )