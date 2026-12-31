# Weather Data Analyzer

This project retrieves and analyzes hourly weather forecast data for a user-selected city using the Open-Meteo API.

## Implementation Steps

1. User Input: Accepts a city name from the user.
2. Geocoding: Uses the Open-Meteo Geocoding API to retrieve the latitude and longitude of the selected city.
3. Weather Data Retrieval: Passes the coordinates to the Open-Meteo Forecast API to fetch hourly weather data, including temperature, wind speed, and precipitation.
4. Data Processing: Converts the JSON response into a Pandas DataFrame.
5. Data Analysis: Calculates the minimum, maximum, and average temperature.
6. Data Visualization: Uses Matplotlib to generate an hourly temperature trend chart.
7. Data Export: Exports the processed weather data into a CSV file.

## APIs Used

- Geocoding API: Converts city names into geographical coordinates.
- Forecast API: Retrieves hourly weather forecast data using latitude and longitude.

## Libraries Used

`requests`, `pandas`, `matplotlib`

