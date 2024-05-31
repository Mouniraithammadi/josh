import gdown 
import zipfile
import os
import json
url = "https://drive.google.com/uc?id=1ZHVyROf_6uiBua6K0wg_OFsr2gzLnxH2"

output_zip = 'docs/LakeCounty.zip'  
output_json = 'docs/LakeCounty.json' 
def download():
    try:
        gdown.download(url, output_zip, quiet=False)
        return True
    except:
        return False
    
    
    
def unzip():
    try:
        with zipfile.ZipFile(output_zip, 'r') as zip_ref:
            
            zip_ref.extractall(output_zip.split("/")[0])
        return True
    except:
        return False
    
    
        
        
def get_json():
    items = lambda : json.load(open(output_json))
    if os.path.exists(output_json):
        return items() 
    else:
        if download():
            if unzip():
                return items()
                
        else:
            print('problem with the server or with the conection to drive server or in the file in the drive')
            assert Flase
    
    
# if __name__=="__main__":
#     download()
#     unzip()