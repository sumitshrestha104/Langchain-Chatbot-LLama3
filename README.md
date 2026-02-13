# Langchain Chatbot with Llama3

A simple chatbot application built using Langchain, Ollama (Llama3 model), and Streamlit for the user interface.

The application offers an interactive conversational interface where users can chat with the Llama3 language model running entirely on their local machine through Ollama. It features seamless LangSmith integration for debugging and monitoring purposes, all wrapped in an intuitive Streamlit-based user interface. Since everything runs locally, your conversations and data remain completely private and never leave your computer.

## Table of Contents
- [Overview](#overview)
- [Prerequisites](#prerequisites)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Contributing](#contributing)

## Overview

This application demonstrates how to build a chatbot using:
- **Langchain**: Framework for developing applications powered by language models
- **Ollama**: Run large language models locally
- **Llama3**: Meta's open-source language model
- **Streamlit**: Python framework for building web applications
- **LangSmith**: Monitoring and debugging for Langchain applications


## Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.8 or higher**
   ```bash
   python --version
   ```

2. **Ollama** - Download from (https://ollama.com/)

3. **Llama3 Model**
   ```bash
   ollama pull llama3
   ```

## Configuration

### Step 1: Create Environment File

Create a `.env` file in the project root directory:

```bash
touch .env  # On Windows: type nul > .env
```

### Step 2: Add Your API Keys

Edit the `.env` file and add your Langchain API key:

```env
# Required for LangSmith tracing
LANGCHAIN_API_KEY=your_langchain_api_key_here

# Optional: If you want to use OpenAI instead
# OPENAI_API_KEY=your_openai_api_key_here
```

**Getting a Langchain API Key:**
1. Go to [smith.langchain.com](https://smith.langchain.com/)
2. Sign up or log in
3. Navigate to Settings → API Keys
4. Create a new API key
5. Copy and paste it into your `.env` file

**Note:** If you don't want LangSmith tracing, you can comment out the tracing line in the code or set an empty key.

## Usage

### Step 1: Start Ollama

Make sure Ollama is running:

```bash
# Start Ollama server
ollama serve
```

Keep this terminal window open.

### Step 2: Run the Application

In a new terminal window (with your virtual environment activated):

```bash
streamlit run app.py
```

Replace `app.py` with the actual name of your Python file.

### Step 3: Interact with the Chatbot

1. Your browser will automatically open to `http://localhost:8501`
2. Type your question in the input box
3. Press Enter or click outside the box
4. Wait for the response from Llama3

## Project Structure

```
project-folder/
│
├── app.py                 # Main application file
├── .env                   # Environment variables (not committed to git)
├── .env.example          # Example environment file
├── requirements.txt       # Python dependencies
├── README.md             # This file
└── .gitignore            # Git ignore file
```

## Dependencies

- `langchain`: Core Langchain library
- `langchain-ollama`: Ollama integration for Langchain
- `langchain-core`: Core Langchain components
- `streamlit`: Web application framework
- `python-dotenv`: Load environment variables from .env file

   ```

## Security Notes

- ✅ **DO**: Keep your `.env` file private and never commit it to version control
- ✅ **DO**: Add `.env` to your `.gitignore` file
- ✅ **DO**: Use `.env.example` to show required variables without exposing secrets
- ❌ **DON'T**: Share your API keys publicly
- ❌ **DON'T**: Hardcode API keys in your source code

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.


## Acknowledgments

- **Langchain**: For the excellent LLM framework
- **Ollama**: For making it easy to run LLMs locally
- **Meta**: For the Llama3 model
- **Streamlit**: For the simple web framework

---
