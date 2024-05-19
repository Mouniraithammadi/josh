# proxy website https://spys.one/free-proxy-list/US/
import json
import requests
import bs4
from bs4 import NavigableString
from fetch_api import get_items
from columns import column_mapping as clmn

url = "https://lakecopropappr.com/property-details.aspx"
import re


def convert_date_format(date_str):
    if date_str is None:
        return None
    # Match the date string with regex
    match = re.match(r"(\d{2})/(\d{4})", date_str)

    # If the match is successful
    if match:
        month, year = match.groups()

        # Convert to YYYYMMDD format
        new_date_str = f"{year}{month}01"

        return new_date_str
    else:
        return None


def get_proxy():
    proxys = json.load(open("valid_proxys.json", "r"))
    for proxy in proxys:
        try:
            response = requests.get('http://httpbin.org/ip', proxies={'http': proxy, 'https': proxy}, timeout=5)
            if response.status_code == 200:
                return proxy
        except:
            continue
    assert False


proxy_url = "http://67.43.236.20:30407"
def get_soup(altKey):
    proxies = {
            "http": proxy_url,
            "https": proxy_url
              }
    querystring = {"AltKey": altKey}

    payload = ""
    headers = {"cookie": "ASP.NET_SessionId=lan2gzpjd2qc5nl4y2otmu2l; cookiesession1=3DD8DD62ZIMQBLDXNYP0HKHI9UHG16D2"}

    response = requests.request("GET", url, data=payload, headers=headers, params=querystring , proxies=proxies)  # , proxies=proxies
    # open("html.txt" , "w").write(response.text)
    return bs4.BeautifulSoup(response.text, 'html.parser')


def get_text(element):
    return element.get_text(strip=True) if element else None

def extract_numeric_value(cell):
    if cell:
        text = cell.get_text(strip=True)
        numeric_value = ''.join(char for char in text if char.isdigit() or char == '.')
        if numeric_value:
            return float(numeric_value)
    return None
# print(proxy_url)
items = get_items()
assert items is not None
for item in items[2:3]:

    alt_key = item['attributes']['ALTKEY']
    alt_key = "3815756"
    # print(alt_key)
    soup = get_soup(alt_key)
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
    
    
    
