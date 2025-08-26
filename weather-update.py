import requests 
from twilio.rest import Client

api_key="a0c4fb39de2383fdebda43238974662e"
api="https://pro.openweathermap.org/data/2.5/forecast"

account_sid="ACc9a3430b8a5bbcb3d8c95fa0ec32765a"
auth_token="3bf6cba696526bdad6c8f2f0143f0c16"



parameters={
"lat":23.259933,
"lon":77.412613,
"appid":api_key,
"cnt":4

}
response=requests.get(url=api,params=parameters)

data=response.json()
is_rain=False
for hour_data in data:      
    weather_update=data["list"][0]["weather"][0]["id"]
    if 200 <= weather_update <= 500 :
        is_rain=True   

if is_rain:
    client=Client(account_sid, auth_token)
    messages=client.messages.create(
    from_="18157654694"
    to="+919284019422",
    body="it's raining",
    )
    print(messages.sid)