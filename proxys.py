'''
this file is for scraping some valid proxys to use it in the scraping'''


from playwright.sync_api import Playwright, sync_playwright, expect
import json
import time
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
if __name__=="__main__"
    playwright = sync_playwright().start()
    context = playwright.firefox.launch_persistent_context("profile", headless=False)

    page = context.pages[0]
    from bs4 import BeautifulSoup
    import json 
    url = 'https://spys.one/free-proxy-list/US/'
    page.goto(url, timeout=60000)
    select_element = page.query_selector("select#xpp")
    select_element.select_option(value="5")
    time.sleep(5)
    page.evaluate("""
            window.scrollTo(0, document.body.scrollHeight);
        """)
    time.sleep(5)
    text = page.content()
    soup = BeautifulSoup(text, 'html.parser')

    proxy_list = []

    for row in soup.select('tr[onmouseover]'):
        columns = row.find_all('td')
        if len(columns) > 1:
            ip_port = columns[0].text.strip()
            protocol = 'https' if 'HTTPS' in columns[1].text.strip().upper() else 'http'
            proxy_url = f"{protocol}://{ip_port}"
            proxy_list.append(proxy_url)

    json.dump(proxy_list , open("proxy.json","w"))