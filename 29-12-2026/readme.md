<<<<<<< HEAD
# AI Training :  28-12

## Morning Session - Theory 

The PDF [Output&Response](Output&Response.pdf) contains the learning notes for the topic- Output Structure and Output Validation. The python files [structure_output.py](structure_output.pdf) and [learn_pydantic](learn_pydantic.py) are the code examples of the topics learnt

# Improve the AI Chatbot- V2

## Objective

The objective of this assignment is to improve the previous version of the chatbot by adding the below features.

- Add an option to switch between normal conversational responses and structured JSON responses.
- Define a Pydantic model for the expected response structure.
- Implement an information extraction feature. 
- Validate the generated JSON responses using Pydantic.
- Handle missing fields and invalid responses.
- Display the structured information in a readable format within the chatbot.


## Implementaion Details

The following steps are involved in enhancing the application:

1. Conversation Switch : A radio button was introduced in the side bar. On choosing the button, the two conditions will work as per the logic. 

2. Defining the pydantic Model : The variable in the pydantic class was defined appropriately. Giving an option with None in case the text did not contain the field

3. Validation : The exception ValidationError was introduced 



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

- Experiment 1: Conversation in Normal Mode

*Prompt Used*:  muhammed rizwan, skill : python ,RAG, education: msc

The chatbot generated a conversational response in both tabular and textual formats. No specific output structure was produced in this mode.

  ![Experiment 1](E1.png) 

- Experiment 2: Conversation in JSON Mode 
*Prompt Used*: Muhammed Rizwan is an AI Engineer. His skills include Python, SQL and Azure. He holds a master's in AI Engineering. With work experience as a software engineer at Allianz Technologies

The chatbot successfully extracted the required information and returned it in the expected JSON structure. All fields were extracted correctly.
![Experiment 2](E2.png) 



Experiment 3 : Missing Information

*Prompt Used*: : His skills include Python, SQL and Azure. He holds a master's in AI Engineering. With work experience as a software engineer at Allianz Technologies


The chatbot successfully extracted the available information. Since the name was not provided in the input, the corresponding field was returned as null / "Not found".
![Experiment 3](E3.png) 

Experiment 4 : Missing Field

*Prompt Used*: Muhammed Rizwan is an AI Engineer. His skills include python and sql. He holds a master's in AI Engineering and Bachelors. With work experience as a software engineer at Allianz Technologies

The system raised a Pydantic validation error because the education field contained multiple qualifications, but the Pydantic model was initially defined to accept a single string rather than a list of strings.


![Experiment 4](E4.png) 


