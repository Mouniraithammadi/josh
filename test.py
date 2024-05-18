# proxy website https://spys.one/free-proxy-list/US/
import json
import requests
import bs4
from fetch_api import get_items







url = "https://lakecopropappr.com/property-details.aspx"
import re


def convert_date_format(date_str):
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
    proxys = json.load(open("valid_proxys.json" , "r"))
    for proxy in proxys:
        try:
            response = requests.get('http://httpbin.org/ip', proxies={'http': proxy, 'https': proxy}, timeout=5)
            if response.status_code == 200:
                return proxy
        except:
            continue
    assert False

# proxy_url = get_proxy()
def soup(altKey):
    # proxies = {
    #         "http": proxy_url,
    #         "https": proxy_url
    #           }
    querystring = {"AltKey":altKey}
    
    payload = ""
    headers = {"cookie": "ASP.NET_SessionId=lan2gzpjd2qc5nl4y2otmu2l; cookiesession1=3DD8DD62ZIMQBLDXNYP0HKHI9UHG16D2"}

    response = requests.request("GET", url, data=payload, headers=headers, params=querystring)#, proxies=proxies

    return bs4.BeautifulSoup(response.text , "html.parser")
def get_text(selector , soup):
        element = soup.select_one(selector)
        # print(selector)
        # print(element)
        return element.get_text(strip=True) if element else 'N/A'



# print(proxy_url)
items =get_items()
assert items is not None
for item in items[2:3]:

    alt_key = item['attributes']['ALTKEY']
    alt_key = "3815756"
    print(alt_key)
    sp = soup(alt_key )
    totalAssessedValue = sp.select_one("#resBldgs > div.property_section_info > table > tbody > tr > td > div > table:nth-child(2) > tbody > tr:nth-child(1) > td:nth-child(2)")
    livingArea=sp.select_one("# resBldgs > div.property_section_info > table > tbody > tr > td > div > table:nth-child(2) > tbody > tr:nth-child(3) > td > table > tbody > tr:nth-child(1) > td:nth-child(2)")
    table = sp.select_one("#cphMain_repResidential_gvBuildingSections_0")
    totalBedrooms = sp.select_one("#resBldgs > div.property_section_info > table > tbody > tr > td > div > table:nth-child(2) > tbody > tr:nth-child(3) > td > table > tbody > tr:nth-child(2) > td:nth-child(1)")
    halfBathrooms = sp.select_one("#resBldgs > div.property_section_info > table > tbody > tr > td > div > table:nth-child(2) > tbody > tr:nth-child(3) > td > table > tbody > tr:nth-child(2) > td:nth-child(3)")
    fullBathrooms = sp.select_one("#resBldgs > div.property_section_info > table > tbody > tr > td > div > table:nth-child(2) > tbody > tr:nth-child(3) > td > table > tbody > tr:nth-child(2) > td:nth-child(2)")
    GARAGE_FINISH = sp.select_one("#cphMain_repResidential_gvBuildingSections_0 > tbody > tr:nth-child(4) > td:nth-child(4)")
    transferDate=sp.select_one("#cphMain_gvSalesHistory > tbody > tr:nth-child(2) > td:nth-child(6)")
    buildingArea = []

    if table:
        rows = table.select("tr.property_row, tr.property_row_alt")
        for row in rows:
            last_td = row.select_one("td:last-child")
            if last_td:
                buildingArea.append(last_td.get_text(strip=True))

    buildingArea =sum(int(n) for n in buildingArea)
    print(buildingArea)

    



