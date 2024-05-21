# Importing required libraries
import json
import requests
import bs4
from bs4 import NavigableString
from fetch_api import get_items # Importing a custom module for fetching API data
from db.columns import column_mapping as clmn  # Importing column mapping dictionary
from tqdm import tqdm # Importing tqdm for progress bar
url = "https://lakecopropappr.com/property-details.aspx"
import re
from db.db import insert , update , update_by_date # Importing database operations functions

# Lambda function to save data to a JSONL file
save_data = lambda data : open("docs/data.jsonl" ,"a").write(json.dumps(data) + "\n")
# Function to convert date format
def convert_date_format(date_str):
    if date_str is None:
        return None
    match = re.match(r"(\d{2})/(\d{4})", date_str)
    if match:
        month, year = match.groups()
        new_date_str = f"{year}{month}01"
        return new_date_str
    else:
        return None

# Function to get BeautifulSoup object from URL with AltKey parameter
def get_soup(altKey):
    
    querystring = {"AltKey": altKey}

    payload = ""
    headers = {"cookie": "ASP.NET_SessionId=lan2gzpjd2qc5nl4y2otmu2l; cookiesession1=3DD8DD62ZIMQBLDXNYP0HKHI9UHG16D2"}

    response = requests.request("GET", url, data=payload, headers=headers, params=querystring )  
    
    return bs4.BeautifulSoup(response.text, 'html.parser')

# Function to extract text from BeautifulSoup element
def get_text(element):
    return element.get_text(strip=True) if element else None
# Function to extract numeric value from BeautifulSoup cell
def extract_numeric_value(cell):
    if cell:
        text = cell.get_text(strip=True)
        numeric_value = ''.join(char for char in text if char.isdigit() or char == '.')
        if numeric_value:
            return float(numeric_value)
    return None
# Function to rename keys in item dictionary based on column mapping
def rename_keys(item):
    keys = list(clmn.keys())
    new_item ={}
    for key , value in item.items():
        if key in keys:
            new_item[clmn[key]] = value
        else:
            new_item[key] = value
    return new_item
        
if __name__=="__main__":
    # Fetch items from the API      
    items = get_items()
    assert items is not None
    # Iterate over items and extract data
    for item in tqdm(items):
        alt_key = item['attributes']['ALTKEY']
        soup = get_soup(alt_key)
        # Extracting various data from the webpage using BeautifulSoup
        try:
            totalAssessedValue = soup.select_one("#resBldgs").select_one(".property_head").select_one(".property_item").select_one("table").select("tr")[0].select("td")[-1].get_text()
            totalAssessedValue =   ''.join(char for char in totalAssessedValue if char.isdigit() or char == '.')  #float(numeric_value)
        except:
            totalAssessedValue = None
            
        try:
            livingArea = soup.select_one("#resBldgs").select_one(".property_head").select_one(".property_item").select_one("table").select("tr")[2].select_one("table").select("tr")[0].select("td")[1].get_text(strip=True)
            livingArea = livingArea.split(":")[-1].strip()
        except:
            livingArea = None
            
        try:
            table = soup.select_one("#cphMain_repResidential_gvBuildingSections_0")
            GARAGE_FINISH = None
            for row in table:
                if "GARAGE FINISH" in row.get_text():
                    GARAGE_FINISH = row.select("td")[-1].get_text(strip=True)
            buildingArea = []
            if table:
                rows = table.select("tr.property_row, tr.property_row_alt")
                for row in rows:
                    last_td = row.select_one("td:last-child")
                    if last_td:
                        buildingArea.append(last_td.get_text(strip=True))
            
            buildingArea = sum(int(n) for n in buildingArea)
        except:
            GARAGE_FINISH = None
            buildingArea=None
            
        try:
            totalBedrooms = soup.select_one("#resBldgs").select_one(".property_head").select_one(".property_item").select_one("table").select("tr")[2].select_one("table").select("tr")[1].select("td")[0].get_text(strip=True)
            totalBedrooms = totalBedrooms.split(":")[-1].strip()
        except:
            totalBedrooms=None
            
        try:
            halfBathrooms = soup.select_one("#resBldgs").select_one(".property_head").select_one(".property_item").select_one("table").select("tr")[2].select_one("table").select("tr")[1].select("td")[2].get_text(strip=True)
            halfBathrooms = halfBathrooms.split(":")[-1].strip()
        except:
            halfBathrooms =None
            
        try:
            fullBathrooms = soup.select_one("#resBldgs").select_one(".property_head").select_one(".property_item").select_one("table").select("tr")[2].select_one("table").select("tr")[1].select("td")[1].get_text(strip=True)
            fullBathrooms = fullBathrooms.split(":")[-1].strip()
        except:
            fullBathrooms = None
            
        try:
            transferDate =  soup.select_one("#saleHist").select_one(".property_head").select_one("td").select("tr")[1].select("td")[1].get_text(strip=True)
        except:
            transferDate = None

        # Constructing data dictionary
        data = {
                "totalAssessedValue":totalAssessedValue,
                "livingArea":livingArea,
                "totalBedrooms":totalBedrooms,
                "halfBathrooms":halfBathrooms,
                "fullBathrooms":fullBathrooms,
                "garageSize":GARAGE_FINISH,
                "transferDate":convert_date_format(transferDate),
                "buildingArea":buildingArea
            
                    }
        # Renaming keys in item dictionary and merging with data dictionary
        item_ = rename_keys(item)
        item_ = {**item_,**data}
        # Updating database and 
        update_by_date(item_)
        # saving data to JSONL file
        # save_data(item_)
    
