# Groq Model Comparison Tool

A professional Streamlit application for comparing outputs from multiple Groq LLM models side-by-side.

**Developed by Webvoid Technologies Private Limited**

## Features

### 🎨 Landing Page
- Professional branded landing page
- Logo display support
- Secure API key entry
- Clean, modern UI

### 💬 Single Chat Mode
- Chat with one model at a time
- Real-time responses
- Conversation history maintained

### 🔄 Compare Mode
- Side-by-side comparison of two different models
- Independent model selection for each side
- Separate parameter controls
- Simultaneous responses for direct comparison

### ⚙️ Model Configuration
- **Model Selection**: Choose from various Groq production models via dropdown
- **Temperature**: Control randomness (0.0 - 1.0)
- **Max Tokens**: Set response length via number input
- **Top K**: Adjust sampling diversity

### 📊 Available Models
- llama-3.3-70b-versatile
- llama-3.1-8b-instant
- openai/gpt-oss-120b
- openai/gpt-oss-20b
- mixtral-8x7b-32768
- llama-3.2-1b-preview
- llama-3.2-3b-preview
- llama-3.2-11b-vision-preview
- llama-3.2-90b-vision-preview

## Setup

### Prerequisites
- Python 3.8 or higher
- Groq API key ([Get one here](https://console.groq.com/keys))

### Installation

1. Clone or download this repository

2. Install dependencies:
```bash
pip install -r requirements.txt
```


### Running the Application

```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

## Usage

1. **Enter API Key**: On the landing page, enter your Groq API key
2. **Start Chat**: Click the "Start Chat" button to begin
3. **Single Mode**: 
   - Select a model and adjust parameters
   - Type your message and press Enter
4. **Compare Mode**: 
   - Click "Toggle Compare Mode" in the sidebar
   - Configure two different models independently
   - Send the same prompt to both models simultaneously
5. **Change API Key**: Use the sidebar button to return to the landing page
6. **Clear History**: Clear conversation history anytime from the sidebar

## Configuration

### Environment Variable (Optional)
You can set your API key as an environment variable:

**Windows (PowerShell):**
```powershell
$env:GROQ_API_KEY="your_api_key_here"
```

**Linux/Mac:**
```bash
export GROQ_API_KEY=your_api_key_here
```

## Features in Detail

### Parameter Controls

- **Temperature (0.0 - 1.0)**: 
  - Lower values (0.0-0.3): More focused and deterministic
  - Medium values (0.4-0.7): Balanced creativity
  - Higher values (0.8-1.0): More creative and diverse

- **Max Tokens**: 
  - Controls the maximum length of the response
  - Range: 1-8000 tokens

- **Top K**: 
  - Limits the sampling pool to top K tokens
  - Higher values increase diversity

## Support

For issues or questions, contact Webvoid Technologies Private Limited.

## License

© 2026 Webvoid Technologies Private Limited. All rights reserved.

---

**Powered by Groq | Fast AI Inference**
