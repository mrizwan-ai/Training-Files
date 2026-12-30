import requests
import json

# Tool 1: Tool to fetch the current temperature of a particular city
# accepts the city as the parameter
def weather_tool(city_name: str)->str:

    try: 
        location_search_url = 'https://geocoding-api.open-meteo.com/v1/search'

        params={
            "name":city_name,
            "count":1
        }

        location_response= requests.get(location_search_url,params=params).json()

        # extracting the latitude and longitude from the API Response
        city_latitude = location_response['results'][0]['latitude']
        city_longitude = location_response['results'][0]['longitude']

        # getting the temp data using the latitude and longitude extracted for the city
        forecast_url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": city_latitude,
            "longitude": city_longitude,
            "current": "temperature_2m",
            "timezone": "auto",
            "forecast_days": 1,
        }

        temperature_data= requests.get(forecast_url,params=params).json()

        temp = temperature_data['current']['temperature_2m']
        return json.dumps({'temperature':temp})

    except Exception as e: 
        return json.dumps({"error": str(e)})

## Tool 2: A calculator to evaluate the mathematical expression

def calculator(exp: str)-> str:
    try:
        result = eval(exp) 
        return json.dumps({"result": result})
    except Exception as e:
            return json.dumps({"error": str(e)})


