import requests

city_name = str(input("Enter City Name: "))
API_key = '31f209c67016fd82c581f0a9190ff430'
url = f'https://api.openweathermap.org/data/2.5/weather?q={city_name}&appid={API_key}&units=metric'


response = requests.get (url)
if response.status_code == 200:
   data = response.json()
   print("Today's Weather Status of "+ city_name +" is=> ")
   print('Weather is:' ,data['weather'][0]['description'])
   print('Current Temperature is: ',data['main']['temp'])