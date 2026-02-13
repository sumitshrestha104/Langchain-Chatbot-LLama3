# Langchain Chatbot with Llama3

A simple chatbot application built using Langchain, Ollama (Llama3 model), and Streamlit for the user interface.

## Table of Contents
- [Overview](#overview)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [How It Works](#how-it-works)
- [Troubleshooting](#troubleshooting)
- [Alternative: Using OpenAI](#alternative-using-openai)
- [Contributing](#contributing)

## Overview

This application demonstrates how to build a chatbot using:
- **Langchain**: Framework for developing applications powered by language models
- **Ollama**: Run large language models locally
- **Llama3**: Meta's open-source language model
- **Streamlit**: Python framework for building web applications
- **LangSmith**: Monitoring and debugging for Langchain applications

## Features

- 💬 Interactive chat interface
- 🤖 Powered by Llama3 running locally via Ollama
- 📊 LangSmith integration for tracing and monitoring
- 🎨 Clean and simple Streamlit UI
- 🔒 Local execution - your data stays on your machine

## Prerequisites

Before you begin, ensure you have the following installed:

1. **Python 3.8 or higher**
   ```bash
   python --version
   ```

2. **Ollama** - Download from [ollama.ai](https://ollama.ai/)
   - macOS: `brew install ollama`
   - Linux: `curl -fsSL https://ollama.ai/install.sh | sh`
   - Windows: Download installer from website

3. **Llama3 Model**
   ```bash
   ollama pull llama3
   ```

4. **Git** (optional, for cloning repositories)

## Installation

### Step 1: Clone or Download the Project

```bash
# If using git
git clone <your-repository-url>
cd <project-directory>

# Or simply download the files to a folder
```

### Step 2: Create a Virtual Environment (Recommended)

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

### Step 3: Install Required Packages

```bash
pip install langchain langchain-ollama langchain-core streamlit python-dotenv
```

Or if you have a `requirements.txt`:
```bash
pip install -r requirements.txt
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

## How It Works

### Code Breakdown

1. **Import Dependencies**
   ```python
   from langchain_ollama import ChatOllama
   from langchain_core.prompts import ChatPromptTemplate
   from langchain_core.output_parsers import StrOutputParser
   ```

2. **Load Environment Variables**
   ```python
   load_dotenv()
   os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY", "")
   os.environ["LANGCHAIN_TRACING_V2"] = "true"
   ```

3. **Create Prompt Template**
   ```python
   prompt = ChatPromptTemplate([
       ("system", "You are a helpful assistant..."),
       ("user", "Question:{question}")
   ])
   ```

4. **Initialize LLM**
   ```python
   llm = ChatOllama(model="llama3")
   ```

5. **Build Chain**
   ```python
   chain = prompt | llm | output_parser
   ```
   This creates a processing pipeline: prompt → LLM → parser

6. **Process User Input**
   ```python
   response = chain.invoke({'question': input_text})
   ```

## Troubleshooting

### Error: "Connection refused" or "Cannot connect to Ollama"

**Solution:**
```bash
# Make sure Ollama is running
ollama serve

# In another terminal, verify Ollama is working
ollama list
```

### Error: "Model 'llama3' not found"

**Solution:**
```bash
# Pull the Llama3 model
ollama pull llama3

# Verify it's installed
ollama list
```

### Error: "API Key is still missing"

**Solution:**
1. Check that `.env` file exists in the same directory as your Python script
2. Verify the file contains: `LANGCHAIN_API_KEY=your_key_here`
3. Make sure there are no extra spaces around the `=`
4. Restart the Streamlit application

### Application is slow or unresponsive

**Possible causes:**
- First-time model loading (takes 30-60 seconds)
- Large model running on limited hardware
- Multiple requests processing simultaneously

**Solutions:**
- Wait for the first request to complete
- Close other heavy applications
- Consider using a smaller model: `ollama pull llama3:8b`

### LangSmith tracing not appearing

**Solution:**
1. Verify your API key is correct
2. Check your LangSmith project settings at [smith.langchain.com](https://smith.langchain.com/)
3. If you don't need tracing, you can disable it:
   ```python
   os.environ["LANGCHAIN_TRACING_V2"] = "false"
   ```

## Alternative: Using OpenAI

If you prefer to use OpenAI's models instead of Llama3:

1. **Uncomment the OpenAI import:**
   ```python
   from langchain_openai import ChatOpenAI
   ```

2. **Replace the LLM initialization:**
   ```python
   llm = ChatOpenAI(model="gpt-3.5-turbo")
   # Instead of: llm = ChatOllama(model="llama3")
   ```

3. **Add OpenAI API key to `.env`:**
   ```env
   OPENAI_API_KEY=sk-your-openai-api-key
   ```

4. **Install OpenAI package:**
   ```bash
   pip install langchain-openai
   ```

## Environment Variables Reference

| Variable | Required | Description |
|----------|----------|-------------|
| `LANGCHAIN_API_KEY` | Optional | API key for LangSmith tracing/monitoring |
| `LANGCHAIN_TRACING_V2` | No | Enable/disable LangSmith tracing (`true`/`false`) |
| `OPENAI_API_KEY` | Optional | Required only if using OpenAI models |

## Dependencies

- `langchain`: Core Langchain library
- `langchain-ollama`: Ollama integration for Langchain
- `langchain-core`: Core Langchain components
- `streamlit`: Web application framework
- `python-dotenv`: Load environment variables from .env file

## Performance Tips

1. **First Run**: The first query may take 30-60 seconds as the model loads into memory
2. **Subsequent Runs**: Responses should be much faster (3-10 seconds)
3. **Hardware**: 8GB+ RAM recommended for smooth operation
4. **Model Size**: Use smaller models if you have limited resources:
   ```bash
   ollama pull llama3:8b  # 8 billion parameters (smaller, faster)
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

## Support

If you encounter any issues:
1. Check the [Troubleshooting](#troubleshooting) section
2. Review Ollama documentation: [ollama.ai/docs](https://ollama.ai/docs)
3. Check Langchain documentation: [python.langchain.com](https://python.langchain.com/)
4. Open an issue on GitHub

## Acknowledgments

- **Langchain**: For the excellent LLM framework
- **Ollama**: For making it easy to run LLMs locally
- **Meta**: For the Llama3 model
- **Streamlit**: For the simple web framework

---

**Built with ❤️ using Langchain and Llama3**
