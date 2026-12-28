<<<<<<< HEAD
# AI Training :  28-12

## Morning Session - Theory 

The PDF [PromptEngineering](PromptEngineering.pdf) contains the learning notes for the topic- Prompt Engineeering.

# Improve the AI Chatbot- V1

## Objective

The objective of this assignment is to improve the previous version of the chatbot by add the below features.

- Add System Prompt
- Maintain Conversation History using Streamlit session state
- Experiment and compare prompting techniques
- Add option to clear the conversation history


## Implementaion Details

The following steps are involved in enhancing the application:

1. System Prompt: A side bar was added for the users to configure the system prompt. The bar receives the system prompt as a list and then passed to the messages variable

2. Conversation History: The previous version V0 handles the converation history using session state. Hence, the implementation is skipped.

3. Button to clear the conversation history:  Introduced a button in the side bar. On clicking this button the session history becomes empty.



The screenshot of the working chatbot 
![Complete Chatbot](complete.png) 

## File Structure

```text
.
├── venv/                  # Python virtual environment
├── .env                   # Environment variables (Groq API key and model name)
├── app.py                 # Main Streamlit chatbot application
├── screenshot1.png        # Chatbot screenshot
├── screenshot2.png        # Chatbot screenshot
├── PromptEngineering.pdf   # Learning notes on Prompt Engineering
├── requirements.txt       # Required Python libraries
└── README.md              # Project documentation
```

## Instructions to Run the Application

Follow these steps to run the chatbot locally:

**1. Clone the repository**

```bash
git clone <https://github.com/mrizwan-ai/Training-Files/tree/master/28-12-2026>
```

**2. Create and activate a virtual environment (if not already created)**

```bash
python -m venv venv
```

For Windows:

```bash
venv\Scripts\activate
```

**3. Install the required dependencies**

```bash
pip install -r requirements.txt
```

**4. Configure environment variables**

Create a `.env` file in the project root directory and add your Groq API key and model name:

```env
GROQ_API_KEY=your_groq_api_key
MODEL_NAME=your_model_name
```

**6. Run the Streamlit application**

```bash
streamlit run app.py --server.port 8503
```

**7. Open the application**

Once the application starts, open the following URL in your browser:

[http://localhost:8503/](http://localhost:8503/)

## Experiments and Observations

For a meaningful comparison of different prompting, let's give the LLM the same problem each time, changing only the prompting technique.



*Prompt Used: A customer wants to purchase a laptop listed at ₹50,000. The seller offers a 10% discount, and delivery costs ₹2,000. Calculate the final amount the customer needs to pay.*

- Experiment 1 : Zero Shot Prompting

No examples are provided. Simply give the model an instruction.
*Prompt: Calculate the final amount a customer needs to pay for a laptop
listed at ₹50,000 with a 10% discount and ₹2,000 delivery charge.

Provide the final amount.*



  ![Experiment 1](E1.png) 



- Experiment 2: Few Shot Prompting

Examples of similar problems are give before asking the actual question.

*Prompt:* Calculate the final purchase amount by applying the discount
and adding the delivery charge.

Example 1:
Laptop price: ₹20,000
Discount: 10%
Delivery charge: ₹500

Calculation:
Discount = 20,000 × 10/100 = ₹2,000
Final amount = 20,000 - 2,000 + 500 = ₹18,500

Example 2:
Laptop price: ₹30,000
Discount: 20%
Delivery charge: ₹1,000

Calculation:
Discount = 30,000 × 20/100 = ₹6,000
Final amount = 30,000 - 6,000 + 1,000 = ₹25,000

Now solve this:

Laptop price: ₹50,000
Discount: 10%
Delivery charge: ₹2,000

Calculate the final amount.
Follow the same format as the examples.


![Experiment 2](E2.png) 



Experiment 3 : Chain of Thought Prompting

The model is explicitly asked to break the problem into smaller steps and show the calculations.

*Prompt:* A customer wants to purchase a laptop listed at ₹50,000.
The seller offers a 10% discount, and delivery costs ₹2,000.

Break the problem into smaller steps:
1. Calculate the discount amount.
2. Subtract the discount from the original price.
3. Add the delivery charge.
4. Provide the final amount.

Show the calculations clearly

![Experiment 3](E3.png) 



### Observations

- **Zero-shot prompting:** Generated a concise, to-the-point response without requiring additional examples.
- **Few-shot prompting:** Followed the format demonstrated in the examples provided in the prompt.
- **Chain-of-thought prompting:** Generated a more detailed response by breaking down the problem into smaller steps and showing the calculations.
- All three prompting techniques produced the correct final answer.
- Few-shot and chain-of-thought prompting required longer prompts compared to zero-shot prompting.
- Chain-of-thought prompting took slightly longer to generate a response compared to the other two techniques.

### Conclusion

All three prompting techniques generated the correct answer. However, the responses differed in their level of detail and presentation.

Zero-shot prompting was sufficient for this simple calculation, while few-shot prompting helped maintain a specific response format. Chain-of-thought prompting provided a more detailed, step-by-step explanation.

This experiment shows that using a more elaborate prompting technique is not always necessary. The choice of prompting technique depends on the task and the expected output. For simple tasks, zero-shot prompting may be sufficient, whereas few-shot or chain-of-thought prompting can be useful when examples or detailed explanations are required.
=======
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

>>>>>>> e0c2bbfd324003848c463e422b95d474dcef892b
