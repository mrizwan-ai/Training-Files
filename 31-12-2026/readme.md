<<<<<<< HEAD
# AI Training :  31-12

## Morning Session - Theory 

The PDF [DocIngestionAnalysis](DocIngestionAnalysis.pdf) contains the learning notes for the topic- Document Ingestion & Analysis. The notebook file [learning](learning.ipynb) is the learning example of the theoretical concepts.

# Improve the AI Chatbot- V5

## Objective

The objective of this assignment is to improve the previous version of the chatbot by add the below features.

- Add an option to upload PDF and TXT files.
- Extract and display the document content.
- Pass the extracted content to the LLM for summarization.
- Allow users to ask questions based on the uploaded document.
- Instruct the LLM to respond based on the document content and indicate when the requested information is unavailable.
- Implement basic file validation and exception handling.
- Ensure that the existing chatbot features continue to work.


## Implementaion Details

The following steps are involved in enhancing the application:

1. File Upload: Used Streamlit's st.file_uploader() in the sidebar. It allows users to upload multiple PDF and TXT files.

2. Text Extraction: Used Python's built-in file handling methods to extract text from TXT files. Used the pypdf library to extract text from PDF files.

3. Document Display: Displayed the extracted content in expandable sections using Streamlit's st.expander().

4. Document Context: Combined the extracted content from all uploaded files. Passed it to the LLM as context.

5. Automatic Summarization: Used the Groq API to generate a summary of the uploaded documents. The summary is displayed automatically.

6. Exception Handling: Implemented basic exception handling using try-except blocks. Added validation to skip empty or unreadable documents.

7. Existing Features: Preserved the system prompt configuration, conversation history, streaming responses, and clear conversation functionality.


The screenshot of the working chatbot 
![Complete Chatbot](complete.png) 

## File Structure

```text
.
├── venv/                     # Python virtual environment
├── .env                      # Environment variables (Groq API key and model name)
├── app.py                    # Main Streamlit chatbot application
├── screenshot1.png           # Chatbot screenshot
├── screenshot2.png           # Chatbot screenshot
├── DocIngestionAnalysis.pdf  # Learning notes on Prompt Engineering
├── requirements.txt          # Required Python libraries
└── README.md                 # Project documentation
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


- Experiment 1 : Normal Chat

When the bot was asked questions outside the document, it acknowledged by saying that it is out of context. This is an expected behaviour.

  ![Experiment 1](E1.png) 

- Experiment 2: Response after uploading text file

The bot responsed strictly based on the text file.

![Experiment 2](E2.png) 



Experiment 3 : Response after uploading pdf file

The bot responsed strictly based on the text from pdf file. And acknowledged when it didn't knew the answer.

![Experiment 3](E3.png) 


Experiment 4 : Response after uploading both ( pdf and text file) 

The bot was able to answer from multiple file uploaded.

![Experiment 4](E4.png) 


