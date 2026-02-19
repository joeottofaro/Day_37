# Testing  the pixe.la api
from datetime import date, timedelta

import requests

pixela_endpoint = "https://pixe.la/v1/users"

USERNAME = "joe187"
TOKEN = "FdvV9K3#QE05"
user_params = {
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService": "yes",
    "notMinor": "yes"
}

#response = requests.post(url=pixela_endpoint, json=user_params)
#print(response.text)


graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config = {
    "id": "graph1",
    "name": "Python coding",
    "unit": "Day",
    "type": "int",
    "color": "ajisai"
}

headers = {
    "X-USER-TOKEN": TOKEN,
}
#response = requests.post(url=graph_endpoint, json=graph_config, headers=headers)
#print(response.text)

today = date.today()
today = today.strftime("%Y%m%d")

yesterday = date.today() - timedelta(days=1)

value_config = {
    "date": yesterday.strftime("%Y%m%d"),
    "quantity": "1",
}


# value_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1"
# response = requests.post(url=value_endpoint, json=value_config, headers=headers)
#print(response.text)

update_config = {
    "quantity": "2",
}

#put_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/graph1/{yesterday.strftime('%Y%m%d')}"
#response = requests.delete(put_endpoint, headers=headers)
#print(response.text)