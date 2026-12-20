import json
import requests

import helpers.date_helper
import helpers.file_helper
import helpers.string_helper
import helpers.validation_helper

# API URL for querying parcel data
api_url2 = "https://services.arcgis.com/LBbVDC0hKPAnLRpO/arcgis/rest/services/parcels_2022/FeatureServer/0/query?where=CNTYNAME%3D%27LAKE%27&outFields=CNTYNAME,LINK,PARCELID,NPARNO,DORUC,PAUC,PARUSEDESC,SPASS_CD,IMPROVVAL,LNDVAL,JV,JV_CHNG,JV_HMSTD,AV_SD,AV_NSD,AV_HMSTD,TV_SD,TV_NSD,JV_CLASS_USE,ONAME,TOTLVGAREA,OADDR1,OADDR2,OCITY,OSTATE,OZIPCD,PHYADDR1,PHYCITY,PHYZIP,PO_NAME,PO_ZIP,SLEGAL,ALTKEY,ACTYRBLT,EFFYRBLT,NOBULDNG,NORESUNTS,LNDSQFOOT,CONSTCLASS,DISTR_CD,DISTR_YR,SALEPRC1,SALEYR1,SALEPRC2,SALEYR2&returnGeometry=false&outSR=4326&f=json"
api_url = "https://services.arcgis.com/LBbVDC0hKPAnLRpO/arcgis/rest/services/parcels_2022/FeatureServer/0/query?where=CNTYNAME%3D%27LAKE%27&outFields=CNTYNAME,LINK,PARCELID,NPARNO,DORUC,PAUC,PARUSEDESC,SPASS_CD,IMPROVVAL,LNDVAL,JV,JV_CHNG,JV_HMSTD,AV_SD,AV_NSD,AV_HMSTD,TV_SD,TV_NSD,JV_CLASS_USE,ONAME,TOTLVGAREA,OADDR1,OADDR2,OCITY,OSTATE,OZIPCD,PHYADDR1,PHYCITY,PHYZIP,PO_NAME,PO_ZIP,SLEGAL,ALTKEY,ACTYRBLT,EFFYRBLT,NOBULDNG,NORESUNTS,LNDSQFOOT,CONSTCLASS,DISTR_CD,DISTR_YR,SALEPRC1,SALEYR1,SALEPRC2,SALEYR2&returnGeometry=false&outSR=4326&f=json&returnCentroid=true"

def get_items():
    # Send GET request to the API
    response = requests.get(api_url)
    if response.ok == True:
        # Return the features from the response if request is successful
        return dict(response.json())["features"]
    else:
        # Return None if request fails
        return None

if __name__=="__main__":
    # Fetch data from the API and save it to a JSON file
    json.dump(get_items()["features"], open("docs/data_test.json", "w"))
    