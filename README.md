# World Statistics Web Scraper

A Python-based web scraping project that extracts world country statistics from Wikipedia and processes them into a clean statistical table for analysis.

## 📋 Project Overview

This project demonstrates web scraping techniques used in statistical analysis workflows:
1. **Scrapes** the German Wikipedia page (https://de.wikipedia.org/wiki/Liste_der_Staaten_der_Erde) from the 20th of May listing all world states. Only Data from table of website was scraped
2. **Extracts** relevant data (country, capital, population, area, population density)
3. **Cleans** and processes the data into a structured CSV format
4. **Displays** statistics and summary information

## Note: Data collected for educational use only

## 🛠️ Technologies Used

- **Python 3.14+**
- **requests** - Fetch web pages
- **BeautifulSoup** - Parse HTML content
- **pandas** - Data manipulation and analysis
- **lxml** - HTML parsing engine

## 📦 Installation

### Prerequisites
- Python 3.10 or higher
- pip (Python package manager)

### Setup

1. Clone or navigate to the project directory:
```bash
cd c:\Users\Stud. Ausleihe\Documents\GitHub\Whatever
```

2. Create a virtual environment (optional but recommended):
```bash
python -m venv .venv
```

3. Activate the virtual environment:
```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1

# Windows Command Prompt
.venv\Scripts\activate.bat
```

4. Install required dependencies:
```bash
pip install requests beautifulsoup4 pandas lxml
```

## 📄 Project Files

### Main Scripts

#### `webscrape_stats.py`
Scrapes the German Wikipedia page listing all world states.

**What it does:**
- Fetches data from: `https://de.wikipedia.org/wiki/Liste_der_Staaten_der_Erde`
- Parses the HTML table using BeautifulSoup
- Extracts all country/territory information
- Saves raw data to `staaten_erde.csv`

**Run:**
```bash
python webscrape_stats.py
```

**Output:**
- `staaten_erde.csv` - Raw scraped data with 12 columns

---

#### `create_table.py`
Processes scraped data into a clean statistical table.

**What it does:**
- Loads raw data from `staaten_erde.csv`
- Selects and renames relevant columns:
  - `country` - State or territory name
  - `inhabitants` - Population in 2024
  - `capital` - Capital city
  - `area` - Area in km²
  - `inhabitants_per_area` - Population density
- Cleans data (removes missing values, converts formats)
- Sorts by population (descending)
- Displays top 20 countries with statistics
- Saves processed data to `countries_statistics_table.csv`

**Run:**
```bash
python create_table.py
```

**Output:**
- Formatted table displayed in console
- `countries_statistics_table.csv` - Clean, processed data
- Summary statistics (total population, area, average density)

---

### Data Files

#### `staaten_erde.csv`
Raw scraped data from Wikipedia with 12 columns:
- Staat oder Gebiet (State/Territory)
- Langform des Staatsnamens (Long form of state name)
- Hauptstadt (Capital)
- Einwohner 2024 (Inhabitants 2024)
- Fläche in km² (Area in km²)
- Einw. pro km² (Inhabitants per km²)
- Additional metadata columns

#### `countries_statistics_table.csv`
Cleaned and processed data with 5 columns:
- country
- inhabitants
- capital
- area
- inhabitants_per_area

## 🚀 Quick Start

### Option 1: Run Everything (Recommended for first time)
```bash
# 1. Scrape data from Wikipedia
python webscrape_stats.py

# 2. Process and display statistics
python create_table.py
```

### Option 2: Use Existing Data
If `staaten_erde.csv` already exists, you can skip the scraping step:
```bash
python create_table.py
```

## 📊 Example Output

```
==================================================================================================================================
World Countries - Statistical Table
==================================================================================================================================
                                    country   inhabitants           capital        area  inhabitants_per_area
0                    Indien mit Kaschmir[13]  1.441700e+09         Neu-Delhi   3287263.0                 439.0
1         Vereinigte Staaten ohne Außengebiete  3.366000e+08  Washington, D.C.   9826675.0                 343.0
2                                 Indonesien  2.816000e+08         Nusantara   1904569.0                 148.0
...

Total countries/territories: 205

Summary Statistics:
  Total inhabitants (worldwide): 6,657,134,611
  Total area (km²): 124,509,335
  Average inhabitants per km²: 440.35
```

## 📈 Use Cases

This project is useful for:
- **Statistical Analysis** - Population and area statistics by country
- **Data Science Projects** - Learning web scraping and data cleaning
- **Academic Research** - Sourcing structured demographic data
- **Visualization** - Input data for charts and maps

## 🔧 Customization

### Change the Data Source
Edit the `url` variable in `webscrape_stats.py`:
```python
url = "https://en.wikipedia.org/wiki/List_of_countries_by_population"
```

### Modify Output Columns
Edit column selection in `create_table.py`:
```python
df_clean = df[['column1', 'column2', 'column3']].copy()
df_clean.columns = ['new_name1', 'new_name2', 'new_name3']
```

### Change Sorting Order
In `create_table.py`, modify the sort:
```python
# Sort by area instead of population
df_clean = df_clean.sort_values('area', ascending=False)
```

## ⚠️ Notes

- The project includes UTF-8 encoding configuration to handle German special characters (Ä, Ö, Ü, ß)
- Wikipedia HTML parsing may require a User-Agent header to avoid 403 errors
- Data is current as of the last scrape - re-run `webscrape_stats.py` to update

## 📝 Data Processing Pipeline

```
Wikipedia Page
       ↓
   requests.get()
       ↓
BeautifulSoup parsing
       ↓
pandas DataFrame
       ↓
staaten_erde.csv
       ↓
Data cleaning & selection
       ↓
countries_statistics_table.csv
       ↓
Display & Analysis
```

## 🐛 Troubleshooting

### Issue: `requests.exceptions.HTTPError: 403 Client Error`
**Solution:** The User-Agent header is already configured in the script. If it persists, try adding a delay:
```python
import time
time.sleep(2)
response = requests.get(url, headers=headers)
```

### Issue: `UnicodeEncodeError` in console output
**Solution:** The scripts already reconfigure stdout to UTF-8. If issues persist, run in a UTF-8 terminal.

### Issue: `ModuleNotFoundError`
**Solution:** Ensure all dependencies are installed:
```bash
pip install requests beautifulsoup4 pandas lxml
```

## 📌 Requirements

- Python ≥ 3.10
- Internet connection (for web scraping)
- ~50 MB free disk space (for data files)

## 📄 License

This project is provided as-is for educational purposes.

## 👤 Author

Created for statistical analysis and web scraping demonstration.

---

**Last Updated:** May 20, 2026
