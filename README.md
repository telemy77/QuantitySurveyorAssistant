# 🏗️ Quantity Surveyor Assistant

A specialized Streamlit chatbot for Quantity Surveying tasks in Architecture, Engineering, and Construction (AEC). Powered by Groq's fast and efficient language models.

## Overview

The Quantity Surveyor Assistant is an AI-powered chatbot designed to help professionals in the AEC industry with:

- **Bill of Quantities (BOQ) Review** – Analyze and optimize BOQs for accuracy and completeness
- **Rate Analysis** – Guidance on rate setting, cost estimation, and productivity
- **Material Takeoff** – Assist with quantity calculations and documentation
- **Tender Clarification** – Support in preparing and responding to tender queries
- **Variation & Cost Impact** – Analyze contract variations and financial impacts

**Powered by Groq's free API tier** with high-performance open-source models (Llama 3.1 & Llama 3.3).

## Features

✅ **Custom Quantity Surveyor System Prompt** – Specialized guidance for AEC professionals  
✅ **Dual Free Model Selector** – Choose between Fast (Llama 3.1 8B) or Detailed (Llama 3.3 70B)  
✅ **Temperature Control** – Adjust response creativity (default: 0.3)  
✅ **Streaming Responses** – Watch responses generate token-by-token in real-time  
✅ **Chat History** – Persistent storage across sessions with automatic save to JSON  
✅ **Clear Chat** – Reset conversation and local history with one click  
✅ **Preset Prompt Templates** – Quick-start buttons for common QS tasks  
✅ **Export Chat Transcript** – Download conversations as formatted Markdown files  
✅ **Groq API Toolbox** – Enter API key directly in the sidebar without editing files  
✅ **Multi-File Upload** – Upload up to 10 files (PDF, Excel, CSV, TXT, DOC) for AI analysis  
✅ **Free & Generous Rate Limits** – Use Groq's free API tier with high performance  

## Quick Start

### Prerequisites
- Python 3.8 or higher
- Groq API key (get a free one at [console.groq.com](https://console.groq.com))

### Installation

1. **Clone or download this project**
   ```bash
   git clone <repository-url>
   cd QuantitySurveyorAssistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables (optional)**
   ```bash
   # Copy the template
   cp .env.example .env

   # Edit .env and add your Groq API key
   # GROQ_API_KEY=your_groq_api_key_here
   ```

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open in browser**
   - The app will automatically open at `http://localhost:8501`
   - If not, navigate to that URL manually

## Configuration

### API Key Entry

The easiest way to configure your API key is to enter it directly in the app:

1. **Run the app** with `streamlit run app.py`
2. **Locate the Groq API Toolbox** in the left sidebar
3. **Paste your API key** into the input field
4. **Start chatting!**

The app will remember your configuration within your session. No need to edit files or set environment variables.

### Environment Variables (.env) - Optional

If you prefer to use a `.env` file, create one with:

```
GROQ_API_KEY=your_groq_api_key_here
```

See `.env.example` for a template.

### Getting Your Groq API Key

1. **Visit** https://console.groq.com
2. **Sign up** for a free account
3. **Create an API key** in your dashboard
4. **Copy the key** and use it in the app

Groq offers **free API access** with generous rate limits ideal for testing, development, and production use. No credit card required for evaluation.

## Usage Guide

### API Configuration
1. Open the **Groq API Toolbox** in the left sidebar
2. **Enter your Groq API key** in the input field
3. You'll see a ✓ confirmation when the key is recognized
4. Your key remains active for your current session

### Basic Chat
1. Type your question in the input box at the bottom
2. Press Enter to send
3. Watch the assistant's response stream in real-time

### File Upload & Analysis
Upload documents for the AI to analyze:

1. **Click the File Upload section** in the left sidebar
2. **Select up to 10 files** from your computer:
   - **Supported formats**: PDF, Excel (XLSX/XLS), CSV, TXT, DOC/DOCX
3. **Files appear listed** in the sidebar with file size
4. **Ask questions** about your files in the chat - the AI will analyze them in context
5. **Upload new files** by repeating steps 1-2; previous files are replaced

**Use cases**:
- Analyze Bills of Quantities from PDF/Excel files
- Extract data from project documents
- Review multiple specification files
- Process cost breakdowns and rate sheets
- Analyze tender documents and contracts
Use the **Model** selector in the Groq API Toolbox (left sidebar) to toggle between free models:
- **Fast**: Mixtral 8x7B - Quick, efficient responses (Free)
- **Detailed**: Llama 3 70B - In-depth analysis with more reasoning (Free)

### Temperature Control
Adjust the **Temperature** slider (0.0 – 2.0):
- **Lower values (0.0–0.5)**: More consistent, focused responses (recommended for QS work)
- **Higher values (1.0–2.0)**: More creative and varied outputs

### Preset Prompts
Click any preset button to instantly insert a starter prompt:
- 💬 **BOQ Review** – Start a bill of quantities review
- 💬 **Rate Analysis** – Begin rate analysis discussion
- 💬 **Material Takeoff** – Ask for takeoff guidance
- 💬 **Tender Query** – Prepare tender responses
- 💬 **Variation Impact** – Analyze cost impacts

### Export Chat
1. Click the **📥 Export Chat** button in the sidebar
2. Click the **Download Transcript** button
3. A Markdown file with timestamps and full conversation will be saved

### Clear Chat
Click the **🗑️ Clear Chat** button to:
- Remove all messages from the current session
- Delete the locally stored `chat_history.json` file

## Chat History

- **In-Memory Storage**: Chat history persists during your session
- **Persistent Storage**: Chat is automatically saved to `chat_history.json`
- **Auto-Reload**: On restart, previous chat history is automatically loaded
- **Manual Clear**: Use the Clear Chat button to reset both memory and file storage

## File Structure

```
QuantitySurveyorAssistant/
├── app.py                 # Main Streamlit application
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variable template
├── .env                  # Your actual API keys (create from .env.example)
├── README.md             # This file
└── chat_history.json     # Auto-generated chat storage (created on first use)
```

## Architecture Notes

The response generation code is wrapped in internal `get_groq_client()` and `generate_response()` interfaces, enabling easy switching to other LLM providers (OpenAI, Anthropic, etc.) without major refactoring.

The API key input in the sidebar allows users to test the app without modifying environment files, making it user-friendly for teams and deployment scenarios.

## Troubleshooting

### "API Key not configured" message
- Check that your Groq API key is entered in the **Groq API Toolbox** sidebar
- Ensure you've copied the key correctly from https://console.groq.com
- Verify there are no extra spaces before or after the key
- If using `.env`, ensure `GROQ_API_KEY` is set correctly

### Response takes a long time
- Check your internet connection
- Verify your Groq API key is valid
- Try the **Fast** model (Mixtral 8x7B) for quicker responses
- Check Groq's status page for any service issues

### Chat history not persisting
- Check file permissions in the project directory
- Ensure the directory is writable
- Try clearing and restarting

### Responses not streaming
- Verify `stream=True` is set in the Groq API call (should be in app.py)
- Check that Streamlit is running in the latest version
- Ensure your Groq API key has streaming access enabled

## Requirements & Dependencies

- **streamlit** (1.28.1) – Web app framework
- **groq** (>=0.5.0) – Official Groq Python client
- **python-dotenv** (1.0.0) – Environment variable management
- **PyPDF2** (4.0.1) – PDF text extraction
- **openpyxl** (3.1.2) – Excel file processing
- **python-pptx** (0.6.21) – PowerPoint support (optional)

See `requirements.txt` for exact versions.

## Future Enhancements

Potential expansions for future versions:
- Multi-provider LLM support (Azure OpenAI, Anthropic, etc.)
- Token counting and cost estimation
- Custom system prompt editor
- Document upload and analysis
- Conversation branching and management
- Email export and sharing

## License

This project is provided as-is for educational and professional use in AEC.

## Support

For issues, feature requests, or questions:
1. Check the Troubleshooting section above
2. Verify your environment setup
3. Ensure all dependencies are installed correctly
4. Consult the Streamlit documentation at [docs.streamlit.io](https://docs.streamlit.io)

---

**Version**: 1.0.0  
**Last Updated**: April 2026  
**Status**: Production Ready
