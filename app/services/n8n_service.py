import requests

N8N_WEBHOOK = "http://localhost:5678/webhook-test/market-report"


def send_report(report):

    response = requests.post(N8N_WEBHOOK, json={"report": report})

    return response.status_code
