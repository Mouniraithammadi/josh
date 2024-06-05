# Importing required libraries
import json
import requests
import bs4
from bs4 import NavigableString
# from fetch_api import get_items # Importing a custom module for fetching API data
from db.columns import column_mapping as clmn  # Importing column mapping dictionary
from tqdm import tqdm # Importing tqdm for progress bar
import re
# from db.db import insert , update , update_by_date , insert_batch# Importing database operations functions
from datetime import datetime
import Gdown
import concurrent.futures
url = "https://lakecopropappr.com/property-details.aspx"
import time
batch_size = 500
runing_size = 20
num_threads = 20
# Function to convert date format
jsonL = open("dataL.jsonL" , "a")

availebl =True
insert_batch = lambda  batch :jsonL.write(json.dumps(batch) +"\n")
   
    
        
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


def sum_arr(data):
    if data.count(None) == len(data):
        return None
    result = 0
    for item in data:
        if item:
            result += float(item)
    return result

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
        
def run(items):
    
    batch = []
    # Iterate over items and extract data
    
    print("Start the scraping . . . ")
    for item in tqdm(items):
        
        
        alt_key = item['altKey']
        soup = get_soup(alt_key)
        build_data = []
        # Extracting various data from the webpage using BeautifulSoup
        try:
            building_tables = soup.select_one("#resBldgs").select_one(".property_head").select_one(".property_item").select(".property_building")
        except:
            building_tables = None
        if building_tables:
            index   = 1 
            for build in building_tables: 
                try:
                    totalBuildingValue = build.select_one("table").select("tr")[0].select("td")[-1].get_text()
                    totalBuildingValue =   ''.join(char for char in totalBuildingValue if char.isdigit() or char == '.')  #float(numeric_value)
                except:
                    totalBuildingValue = None
                    
                try:
                    livingArea = build.select_one("table").select("tr")[2].select_one("table").select("tr")[0].select("td")[1].get_text(strip=True)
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
                    halfBathrooms = build.select_one("table").select("tr")[2].select_one("table").select("tr")[1].select("td")[2].get_text(strip=True)
                    halfBathrooms = halfBathrooms.split(":")[-1].strip()
                except:
                    halfBathrooms =None
                    
                try:
                    fullBathrooms = build.select_one("table").select("tr")[2].select_one("table").select("tr")[1].select("td")[1].get_text(strip=True)
                    fullBathrooms = fullBathrooms.split(":")[-1].strip()
                except:
                    fullBathrooms = None
                try:
                    # totalBedrooms = build.select_one("table").select("tr")[2].select_one("table").select("tr")[1].select("td")[0].get_text(strip=True)
                    # totalBedrooms = totalBedrooms.split(":")[-1].strip()
                    totalBedrooms = str(int(halfBathrooms) + int(fullBathrooms))
                except:
                    totalBedrooms=None
                build_data.append( {"totalBuildingValue":totalBuildingValue,
                                    "livingArea":livingArea,
                                    "totalBedrooms":totalBedrooms,
                                    "halfBathrooms":halfBathrooms,
                                    "fullBathrooms":fullBathrooms,
                                    "garageSize":GARAGE_FINISH,
                                    "buildingArea":buildingArea})
            
            
        try:
            transferDate =  soup.select_one("#saleHist").select_one(".property_head").select_one("td").select("tr")[1].select("td")[1].get_text(strip=True)
        except:
            transferDate = None
        try:
            transferPrice  =  soup.select_one("#saleHist").select_one(".property_head").select_one("td").select("tr")[1].select("td")[-1].get_text(strip=True)
        except:
            transferPrice  = None
        transferDate = convert_date_format(transferDate)
        if transferDate:
            transferDateObject = datetime.strptime(transferDate, "%Y%m%d")
        else:
            transferDateObject= None
        # Constructing data dictionary
        data = {"totalBuildingValue":sum_arr([rw["totalBuildingValue"] for rw in build_data]),
                "livingArea":sum_arr([rw["livingArea"] for rw in build_data]),
                "totalBedrooms":sum_arr([rw["totalBedrooms"] for rw in build_data]),
                "halfBathrooms":sum_arr([rw["halfBathrooms"] for rw in build_data]),
                "fullBathrooms":sum_arr([rw["fullBathrooms"] for rw in build_data]),
                "garageSize":sum_arr([rw["garageSize"] for rw in build_data]),
                "buildingArea":sum_arr([rw["buildingArea"] for rw in build_data]),
                "transferDate":transferDate,
                "transferPrice" : transferPrice ,
                "transferDateObject":transferDateObject 
                
            }
        
        # Renaming keys in item dictionary and merging with data dictionary
        # item_ = rename_keys(item)
        # item_ = {**item_,**data}
        # item_to_save = item_
        for key , value in data.items():
            item[key] = value
        if item["transferDateObject"]:
            item["transferDateObject"] = item["transferDateObject"].isoformat()
        
        
        # append the items to the batch, to insert many rows in one time 
        batch.append(item)
        if len(batch) >= batch_size:
            insert_batch(batch)
            batch = []
    
    if len(batch)>0:
        insert_batch(batch)
    

def split_array(arr, n_parts):
    k, m = divmod(len(arr), n_parts)
    return [arr[i * k + min(i, m):(i + 1) * k + min(i + 1, m)] for i in range(n_parts)]


def main():
    data = Gdown.get_json()
    
    data_splited = split_array(data, runing_size )

    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = [executor.submit(run, part) for part in data_splited]

        for future in concurrent.futures.as_completed(futures):
            try:
                future.result()  # To catch any exceptions raised in the threads
            except Exception as exc:
                print(f'Generated an exception: {exc}')
# if __name__=="__main__":
#     main()
