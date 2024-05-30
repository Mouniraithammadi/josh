# import gdown 
# url = 'https://drive.google.com/uc?id=1VWNJ-l09NBjfnyatr0uggADvM5IVMHGG' 
# # file = 'https://drive.google.com/file/d/1VWNJ-l09NBjfnyatr0uggADvM5IVMHGG/view?usp=sharing'# Replace with your actual link
# output_filename = 'LakeCounty.json'  # Replace with desired filename

# gdown.download(url, output_filename, quiet=False)
import requests
from tqdm import tqdm
# The IP address of the website
ip_address = '104.22.63.154'  # Example IP address
import random
import threading
# The domain name of the website
host_name = 'lakecopropappr.com'
i = 1
num_threads = 30

# Number of requests per thread
requests_per_thread = 30
# Set up headers to mimic a real browser
headers = {
    'Host': host_name
}

# Using a session to maintain cookies and other settings
def run():
    session = requests.Session()
    for j in tqdm(range(10)):
    # Make the request to the IP address with the correct Host header
        response = session.get(f'http://{ip_address}', headers=headers) 

    # Check if the request was successful
    if response.status_code == 200:
        
        x = 0
    else:
        print(f"{i} => {response.status_code}")
        i = i +1


threads = []
for thread_id in range(num_threads):
    thread = threading.Thread(target=run, args=())
    threads.append(thread)
    thread.start()

# Wait for all threads to complete
for thread in threads:
    thread.join()

print("All threads completed.")