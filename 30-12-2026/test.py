tools=[
    {
  "type": "function",
  "function": {
    "name": "weather_tool",
    "description": "Retrieve the current temperature of a specified city using the Open-Meteo API.",
    "parameters": {
      "type": "object",
      "properties": {
        "city_name": {
          "type": "string",
          "description": "The city name to find temperature"
        }
      },
      "required": ["city_name"]
    }
  }
},

  {
  "type": "function",
  "function": {
    "name": "calculator",
    "description": "Evaluate a mathematical expression and return its calculated result.",
    "parameters": {
      "type": "object",
      "properties": {
        "exp": {
          "type": "string",
          "description": "The expression to be evaluated"
        }
      },
      "required": ["exp"]
    }
  }
}
]

