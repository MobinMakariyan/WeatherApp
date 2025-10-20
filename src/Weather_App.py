import requests
import sqlite3

def sql_connector():
    con = sqlite3.connect('weather.db')
    cur = con.cursor()
    return con, cur

def create_table(con, cur):
    cur.execute('CREATE TABLE IF NOT EXISTS weather(Datetime TEXT, Name TEXT, Tempeture TEXT, Humidity TEXT)')
    con.commit()

def insert_data(con, cur, data):
    cur.execute('INSERT INTO weather values(?,?,?,?)', tuple([v for v in data.values()]))
    con.commit()

def proccess_data(data):
    return {'Time': data['location']['localtime'],
            'City Name': data['location']['name'],
            'Tempeture': data['current']['temp_c'],
            'Humidity': data['current']['humidity']}

def get_weather_data(city, api_key='019543270a0343018ad171552251209'):
    url_ = 'http://api.weatherapi.com/v1/current.json'
    params_ = {'key': api_key, 'q': city}
    response = requests.get(url=url_, params=params_)
    return proccess_data(response.json())

city_name = input('\nEnter the city name you want the weather: ').capitalize()
data = get_weather_data(city_name)

con, cur = sql_connector()
create_table(con, cur)
insert_data(con, cur, data)
print(data)
