"""Extract: pull submissions from the SurveyCTO API.

Job: authenticate, request data for one form, return it. No database code here.

Questions to answer yourself:
- Which SurveyCTO endpoint and output format will you use? (check your previous project)
- How do you authenticate?
- What should happen on a timeout, a 401, a 500, or an empty response?
- What is the unique key of a submission?

Look up: docs.surveycto.com (API access / data export), `requests` docs.
"""

# TODO: write your code here

from src.utils.config import SURVEYCTO_SERVER_NAME, SURVEYCTO_FORM_ID, SURVEYCTO_USERNAME, SURVEYCTO_PASSWORD
from datetime import datetime, timedelta
import requests
import json

def fetch_submissions(params=None):

    if params is None:
        params={"date":0}  # Fetch submissions for the current date

    URL = f"https://{SURVEYCTO_SERVER_NAME}.surveycto.com/api/v2/forms/data/wide/json/{SURVEYCTO_FORM_ID}" 

    # Using curl with basic auth
    response = requests.get(URL, auth=(SURVEYCTO_USERNAME, SURVEYCTO_PASSWORD),params=params)
    print(response.text)
    response.raise_for_status()  # Raise an error for bad responses
    data = response.json()  # Parse the JSON response
    return data

if __name__ == "__main__":
    data = fetch_submissions()  # Fetch submissions for the current date
    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    filepath = filepath = "data/raw/submissions_" + timestamp + ".json"
    with open(filepath, "w") as f:
            json.dump(data, f, indent=2)  # Save the data to a JSON file

    
 