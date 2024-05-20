Hi, in this  readme file i will explaine how to use this code 
first:
1- install the requirements 
2- run "playwright install"to install the packages of playwright, we will use the playright library for scraping some data and using some API's

some of the files is workign just if you have problem with website https://lakecopropappr.com/property-details.aspx
if you dont , jsut skip it , but if you have , you should use a USA vpn or USA proxy, to do that , we scrap the USA proxey using proxys.py , and check the proxeys and save the working ones in a valid_proxy.json , to use it in our requests



# Project Title

A Python project for scraping and processing parcel data.

## Getting Started

Follow these instructions to set up and run the project on your local machine.

### Prerequisites

Ensure you have Python installed on your machine. You can download it from [python.org](https://www.python.org/).

### Installation

1. Clone the repository to your local machine:

   ```bash
   git clone https://github.com/your-username/your-repository.git
   cd your-repository```
2. Install the required packages using pip:
   
    ```bash
    pip install -r requirements.txt```

### Running the Scraper
    To run the scraper, execute the following command:
        ```python scrap.py```
### Explanation of the Process

1. Retrieve parcel data from the API endpoint:
    The script fetches data from a specified API endpoint.

2. Scrape additional data from the county's property website:
    The script scrapes supplementary data from the county's property website.

3. Rename and format attributes:
    The retrieved and scraped data are then processed, with attributes being renamed and formatted as needed.

4. Store data in MongoDB:
    Finally, the processed data is stored in a MongoDB database for further use.


