# AI Training :  24-12

## Morning Session - Theory 

The PDF [LLM Fundamentals](llm_fundamentals.pdf) contains the learning notes for the topic LLM Fundamentals.

# Build a Basic AI Chatbot Using Python and Streamlit

## Objective

The objective of this assignment is to build a basic conversational AI chatbot using Python and Streamlit.

Streamlit is a Python library that allows developers to create interactive web applications with minimal code. It is commonly used to build prototypes (POCs), dashboards, and AI-powered applications.

In this assignment, we use the **Groq API** as our LLM provider and integrate a language model into the chatbot to generate responses. We also experiment with different parameter values, such as temperature, to observe how they affect the model's responses.

## Steps Followed

The following steps are involved in developing the application:

1. Create an account on [Groq Console](https://console.groq.com/keys) and obtain an API key.
2. Store the API key securely in a `.env` file.
3. Create and activate a Python virtual environment.
4. Install the required libraries, such as Groq and Streamlit.
5. Record the project dependencies in `requirements.txt`.
6. Develop the chatbot application using Python and Streamlit.
7. Experiment with different temperature values and observe the changes in the model's responses.
8. Capture screenshots to document the experimental results.

## File Structure

*To be updated.*

## Instructions to Run the Application

*To be updated.*

## Experiments and Observations

For experimenting with different temperature values we choose 5 values as temperature (0,0.2,0.5,0.7,1.0) keeping the prompt model and other parameters unchanged. The screenshot for each parameter setting have been added below. 

*Prompt Used: Suggest three unique names for a futuristic AI-powered café, each with a short tagline and a one-sentence explanation.*

- Experiment 1: temp= 0
  ![Experiment 1](t0.png) 
  
- Experiment 2: temp= 0.2
![Experiment 2](t1.png) 

- Experiment 3: temp= 0.5
![Experiment 3](t2.png) 

- Experiment 4: temp= 0.7
![Experiment 4](t3.png) 

- Experiment 5: temp= 1.0
![Experiment 5](t4.png) 

*To be updated with screenshots and observations from experiments using different temperature values.*


