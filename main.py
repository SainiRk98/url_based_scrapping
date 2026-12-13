import logging
import time
 
from collector import collect_data
from file_handler import load_config, read_urls, save_json
 
 
def main():
 
    config = load_config("config/settings.json")
 
    logging.basicConfig(
        filename=config["log_file"],
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
 
    urls = read_urls(
        config["input_file"],
        config["url_column"]
    )
 
    results = []
 
    for url in urls:
 
        try:
            data = collect_data(url, config)
 
            results.append(data)
 
            logging.info("Collected: %s", url)
 
            print(f"Collected: {url}")
 
        except Exception as error:
 
            logging.error("Failed: %s - %s", url, error)
 
            print(f"Failed: {url}")
 
            if getattr(
                getattr(error, "response", None),
                "status_code", None
            ) == 429:
                break
 
        time.sleep(config["request_delay"])
 
    save_json(results, config["output_file"])
 
    print(f"Total records collected: {len(results)}")
    print("JSON file generated successfully")
 
 
if __name__ == "__main__":
    main()