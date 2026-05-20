import io
import sys
import requests
from bs4 import BeautifulSoup
import pandas as pd

# Enable UTF-8 output in Windows console.
sys.stdout.reconfigure(encoding="utf-8", errors="replace")

# Scrape the German Wikipedia list of world states.
url = "https://de.wikipedia.org/wiki/Liste_der_Staaten_der_Erde"
headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"}
response = requests.get(url, headers=headers)
response.raise_for_status()

soup = BeautifulSoup(response.text, "html.parser")

# The page contains one main wikitable with the country list.
table = soup.find("table", {"class": "wikitable"})
if table is None:
    raise ValueError("Could not find the expected table on the page.")

import io

# Read the table into pandas using lxml.
html_table = str(table)
df_list = pd.read_html(io.StringIO(html_table), flavor="lxml")
if not df_list:
    raise ValueError("No tables found in the selected HTML element.")

df = df_list[0]

# Normalize column names and drop empty rows.
df.columns = [str(col).strip() for col in df.columns]
df = df.dropna(subset=[df.columns[0]])

output_file = "staaten_erde.csv"
df.to_csv(output_file, index=False)

print(f"Scraped data saved to {output_file}")
print(df.head(10).to_string(index=False))
