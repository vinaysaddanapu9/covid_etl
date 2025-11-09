import requests
import os

def download_covid_data(url, save_path):
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    print("Downloading latest COVID-19 data...")
    r = requests.get(url)
    r.raise_for_status()
    with open(save_path, 'wb') as f:
        f.write(r.content)
    print(f"Data saved to {save_path}")


if __name__ == "__main__":
    url = "https://covid.ourworldindata.org/data/owid-covid-data.csv"
    save_path = "data/covid_data.csv"
    download_covid_data(url, save_path)