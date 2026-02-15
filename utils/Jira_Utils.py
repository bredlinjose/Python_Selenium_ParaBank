import os
import json
import requests
from requests.auth import HTTPBasicAuth
from dotenv import load_dotenv

load_dotenv()

JIRA_URL = os.getenv("JIRA_URL")
JIRA_USER = os.getenv("JIRA_USER")
JIRA_API_TOKEN = os.getenv("JIRA_API_TOKEN")
JIRA_PROJECT_KEY = "MTP"
JIRA_ISSUE_URL = f"{JIRA_URL}/rest/api/2/issue"

# test_name → existing Test case issue key
jira_mapping = {
    "test_register":             "MTP-4",
    "test_login":                "MTP-6",
    "test_open_new_account":     "MTP-38",
    "test_bill_pay":             "MTP-41",
    "test_transfer_funds":       "MTP-53",
    "test_request_loan":         "MTP-51",
    "test_find_transaction_date":"MTP-46",
    "test_find_transaction_id":  "MTP-44",
    "test_find_transaction_daterange":"MTP-45",
    "test_find_transaction_amount":   "MTP-47",
    "test_update_contact_info":       "MTP-49"
}
def attach_screenshot_to_jira(issue_key: str, file_path: str):
    """
    Attach a file (screenshot) to an existing Jira issue.
    """
    url = f"{JIRA_URL}/rest/api/2/issue/{issue_key}/attachments"
    headers = {"X-Atlassian-Token": "no-check"}

    with open(file_path, "rb") as f:
        files = {"file": (os.path.basename(file_path), f, "image/png")}
        resp = requests.post(
            url,
            headers=headers,
            files=files,
            auth=HTTPBasicAuth(JIRA_USER, JIRA_API_TOKEN)
        )
    if resp.status_code == 200:
        print(f"Screenshot attached to {issue_key}")
    else:
        print(f"Failed to attach screenshot to {issue_key}: {resp.status_code}")
        print(resp.text)

def add_comment_to_jira(issue_key: str, comment: str):
    """
    Add a comment to an existing Jira issue.
    """
    url = f"{JIRA_URL}/rest/api/2/issue/{issue_key}/comment"
    headers = {"Content-Type": "application/json"}
    data = {"body": comment}

    resp = requests.post(
        url,
        headers=headers,
        data=json.dumps(data),
        auth=HTTPBasicAuth(JIRA_USER, JIRA_API_TOKEN)
    )

    if resp.status_code == 201:
        print(f"Comment added to {issue_key}")
    else:
        print(f"Failed to add comment to {issue_key}: {resp.status_code}")
        print(resp.text)

def get_jira_mapping():
    return jira_mapping
