import json
import requests
import bs4
from fetch_api import get_items







url = "https://lakecopropappr.com/property-details.aspx"



    
def get_proxy():
    proxys = json.load(open("valid_proxys.json" , "r"))
    for proxy in proxys:
        try:
            response = requests.get('http://httpbin.org/ip', proxies={'http': proxy_url, 'https': proxy_url}, timeout=5)
            if response.status_code == 200:
                return proxy
        except:
            continue
    assert False


def soup(altKey):
    proxies = {
            "http": proxy_url,
            "https": proxy_url
              }
    querystring = {"AltKey":altKey}

    payload = ""
    headers = {"cookie": "ASP.NET_SessionId=lan2gzpjd2qc5nl4y2otmu2l; cookiesession1=3DD8DD62ZIMQBLDXNYP0HKHI9UHG16D2"}

    response = requests.request("GET", url, data=payload, headers=headers, params=querystring, proxies=proxies)

    return bs4.BeautifulSoup(response.text , "html.parser")

proxy_url = get_proxy()
items =get_items()
assert items is not None
for item in items:
    alt_key = item['attributes']['ALTKEY']
    sp = soup(alt_key)
    
    


    
print(soup("3871989"))

