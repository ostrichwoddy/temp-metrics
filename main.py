import requests
import selectorlib
import time
import sqlite3

URL = "https://programmer100.pythonanywhere.com/"
HEADERS = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/39.0.2171.95 Safari/537.36'}

connection = sqlite3.connect("data.db")

def scrape(url):
    response = requests.get(url, headers=HEADERS)
    source = response.text
    return source

def extract(source):
    extractor = selectorlib.Extractor.from_yaml_file("extract.yaml")
    value = extractor.extract(source)["temp"]
    return value

def store(value):
    row = value.split(",")
    row = [item.strip() for item in row]
    cursor = connection.cursor()
    cursor.execute("INSERT INTO temp VALUES(?,?)", row)
    connection.commit()

if __name__ == "__main__":
    while True:
        source = scrape(URL)
        temperature = extract(source)
        value = time.strftime("%d-%m-%y-%H-%M-%S") + "," + temperature
        print(value)
        store(value)
        print("value stored")
        time.sleep(2)