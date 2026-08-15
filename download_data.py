import urllib.request

URL = "https://raw.githubusercontent.com/owid/covid-19-data/master/public/data/owid-covid-data.csv"

print("Downloading COVID dataset...")

urllib.request.urlretrieve(URL, "covid_data.csv")

print("Download completed!")