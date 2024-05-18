from playwright.sync_api import Playwright, sync_playwright, expect
import json
playwright = sync_playwright().start()
context = playwright.firefox.launch_persistent_context("profile", headless=True)



api_url = "https://services.arcgis.com/LBbVDC0hKPAnLRpO/arcgis/rest/services/parcels_2022/FeatureServer/0/query?where=CNTYNAME%3D%27LAKE%27&outFields=CNTYNAME,LINK,PARCELID,NPARNO,DORUC,PAUC,PARUSEDESC,SPASS_CD,IMPROVVAL,LNDVAL,JV,JV_CHNG,JV_HMSTD,AV_SD,AV_NSD,AV_HMSTD,TV_SD,TV_NSD,JV_CLASS_USE,ONAME,TOTLVGAREA,OADDR1,OADDR2,OCITY,OSTATE,OZIPCD,PHYADDR1,PHYCITY,PHYZIP,PO_NAME,PO_ZIP,SLEGAL,ALTKEY,ACTYRBLT,EFFYRBLT,NOBULDNG,NORESUNTS,LNDSQFOOT,CONSTCLASS,DISTR_CD,DISTR_YR,SALEPRC1,SALEYR1,SALEPRC2,SALEYR2&returnGeometry=false&outSR=4326&f=json"

def get_items():
    page = context.pages[0]
    # Navigate to the API endpoint URL
    page.goto(api_url, timeout=60000)

    # Get the page source containing the JSON data

    page_source = page.locator("pre").inner_text()
    # Quit the headless browser
    context.close()
    # Parse the JSON data from the page source
    try:
        data = json.loads(page_source)
        parcel_data = data["features"]
        
        # Save the parcel data to a JSON file
        # with open("parcel_data.json", "w") as file:
        #     json.dump(parcel_data, file, indent=4)
        return parcel_data
    except json.JSONDecodeError:
        return None 

    
    