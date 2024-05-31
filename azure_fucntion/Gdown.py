import gdown 
import zipfile
import os
url = "https://drive.google.com/uc?id=1ZHVyROf_6uiBua6K0wg_OFsr2gzLnxH2"

output = 'docs/LakeCounty.zip'  

# gdown.download(url, output, quiet=False)
with zipfile.ZipFile(output, 'r') as zip_ref:
    
    zip_ref.extractall(output.split("/")[0])