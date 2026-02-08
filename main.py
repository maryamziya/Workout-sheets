import os
from dotenv import load_dotenv
import requests
from datetime import datetime

date = datetime.now().strftime("%d/%m/%Y")
time = datetime.now().strftime("%I:%M:%S %p")
print(time)

load_dotenv()

status = input("Tell me what exercise you did?")
# status = input("Tell me what exercise you did?")
# status = input("Tell me what exercise you did?")

API_KEY = os.getenv("API_KEY")
APP_ID = os.getenv("APP_ID")

base_url = "https://app.100daysofpython.dev/v1/nutrition/natural/exercise"
sheety_url = os.getenv("sheety_url")


headers = {
    "x-app-key":API_KEY,
    "x-app-id":APP_ID,
    "Content-Type": "application/json",
}

base_body = {
    "query":status,
}


base_response = requests.post(url=base_url,headers=headers,json=base_body)
result = base_response.json()
print(result)

duration = result["exercises"][0]["duration_min"]
calories = result["exercises"][0]["nf_calories"]
name = result["exercises"][0]["name"]

sheety_header = {
    "Authorization": f"Bearer {os.getenv('token')}",

}

sheety_body = {
    "workout":{
        "date":date,
        "time":time,
        "exercise":name.capitalize(),
        "duration":duration,
        "calories":calories
    }
}
# "token": "huwy739rguasj",

sheety_response = requests.post(url=sheety_url,headers=sheety_header,json=sheety_body)
sheety_result = sheety_response.json()
print(sheety_result)