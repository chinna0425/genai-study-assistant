# 📚 Study Assistant

A simple command-line study assistant built with Python and the **Google Gemini API**.

The application takes a question from the user through the terminal and uses **Gemini 3.6 Flash** to generate a helpful response.

## 🚀 Features

- Takes questions dynamically from the terminal
- Uses Google Gemini 3.6 Flash
- Provides AI-generated answers to study-related questions
- Loads the Gemini API key securely from a `.env` file
- Simple command-line interface
- Beginner-friendly Python project

## 🛠️ Technologies Used

- Python
- Google Gemini API
- `google-genai`
- `python-dotenv`

## 📁 Project Structure

```text
StudyAssistant/
│
├── .git/
├── .env
├── .gitignore
├── app.py
└── README.md
```

## 🔑 Environment Setup

The Gemini API key is stored securely in a `.env` file.

Create a file named `.env` in the project root:

```env
GEMINI_API_KEY=your_gemini_api_key_here
```

Replace `your_gemini_api_key_here` with your actual Gemini API key.

### ⚠️ Important

Never upload your `.env` file to GitHub because it contains your private API key.

Make sure your `.gitignore` contains:

```gitignore
.env
```

## 📦 Installation

Make sure Python is installed on your system.

Install the required packages:

```bash
pip install google-genai python-dotenv
```

## ▶️ Run the Application

Run the application directly using:

```bash
python app.py
```

The application will ask you to enter a question:

```text
Enter the question:
```

Enter your study-related question and press **Enter**.

## 💻 Example

### Input

```text
Enter the question: What is a Python function?
```

### Output

Gemini will generate an answer based on the question.

For example:

```text
A function in Python is a reusable block of code that performs a
specific task. Functions are defined using the def keyword and can
accept parameters and return values.
```

> The generated response may vary because it is produced dynamically by the Gemini API.

## ⚙️ How It Works

The application follows these steps:

1. Loads environment variables from the `.env` file.
2. Retrieves the `GEMINI_API_KEY`.
3. Creates a Google Gemini client.
4. Takes a question from the user using Python's `input()` function.
5. Sends the question to Gemini 3.6 Flash.
6. Receives the generated response.
7. Prints the response in the terminal.

## 🧩 Code Overview

### Load the API key

The application loads the API key from the `.env` file:

```python
from dotenv import load_dotenv
import os

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
```

### Create the Gemini client

```python
client = genai.Client(api_key=GEMINI_API_KEY)
```

### Generate the response

The `study_assistant()` function sends the user's question to Gemini:

```python
def study_assistant(user_prompt):
    response = client.models.generate_content(
        model="gemini-3.6-flash",
        contents=user_prompt
    )
    return response
```

### Take dynamic user input

The user enters a question directly in the terminal:

```python
user_input = input("Enter the question: ")
```

### Send the question to the assistant

```python
output = study_assistant(user_input)
```

### Display the response

```python
print(output.text)
```

## 🔒 Security

The Gemini API key is stored in the `.env` file instead of being written directly inside `app.py`.

The `.env` file should never be committed to GitHub.

Use:

```gitignore
.env
```

in your `.gitignore` file to prevent accidentally uploading your API key.
