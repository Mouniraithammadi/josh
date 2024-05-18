
import requests
import json
from tqdm import tqdm 

def check_proxy(proxy_url):
    try:
        response = requests.get('http://httpbin.org/ip', proxies={'http': proxy_url, 'https': proxy_url}, timeout=5)
        if response.status_code == 200:
            return True
    except:
        return False
    return False
def main():
    proxys = json.load(open("proxy.json" ,"r"))
    valid_proxys = []
    for p in tqdm(proxys):
        if check_proxy(p):
            valid_proxys.append(p)
            print(p)

    json.dump(valid_proxys , open("valid_proxys.json" , "w"))
if __name__ == "__main__":
    main()