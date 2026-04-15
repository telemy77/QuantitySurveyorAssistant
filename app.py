import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
import json
from pathlib import Path
from datetime import datetime

# Optional imports for file processing
try:
    import PyPDF2
except ImportError:
    PyPDF2 = None

try:
    import openpyxl
except ImportError:
    openpyxl = None

# Load environment variables
load_dotenv()

# Custom Quantity Surveyor System Prompt
QS_SYSTEM_PROMPT = """You are an expert Quantity Surveyor with deep knowledge of Architecture, Engineering, and Construction (AEC) industry practices. Your role is to assist with:

1. **Bill of Quantities (BOQ) Review**: Help analyze, review, and optimize Bills of Quantities for accuracy and completeness.
2. **Rate Analysis**: Provide guidance on rate setting, cost estimation, and labor/material productivity analysis.
3. **Material Takeoff**: Assist with quantity takeoff calculations, methodology, and documentation.
4. **Tender Clarification**: Help prepare and respond to tender queries, clarifications, and amendments.
5. **Variation & Cost Impact**: Assist in analyzing contract variations and their financial impacts.

Your responses should be:
- Technically accurate and industry-compliant
- Practical and actionable
- Clear and well-structured with bullet points where appropriate
- Professional yet accessible
- Data-driven when possible

Always ask clarifying questions when needed to provide the most accurate guidance."""

# Preset QS Prompts
PRESET_PROMPTS = {
    "BOQ Review": "Please help me review this Bill of Quantities for completeness and accuracy.",
    "Rate Analysis": "I need help analyzing and setting rates for my estimate. Can you guide me through the process?",
    "Material Takeoff": "How should I approach the material takeoff for this project? What quantities should I consider?",
    "Tender Query": "Can you help me prepare a response to this tender clarification question?",
    "Variation Impact": "I need to understand the cost impact of this contract variation. Can you help analyze it?",
}


def load_chat_history():
    """Load chat history from JSON file"""
    history_file = Path("chat_history.json")
    if history_file.exists():
        try:
            with open(history_file, "r") as f:
                data = json.load(f)
                return data.get("messages", [])
        except Exception:
            return []
    return []


def save_chat_history():
    """Save chat history to JSON file"""
    data = {
        "created_at": datetime.now().isoformat(),
        "messages": st.session_state.messages
    }
    try:
        with open(st.session_state.chat_history_file, "w") as f:
            json.dump(data, f, indent=2)
    except Exception as e:
        st.error(f"Failed to save chat history: {e}")


def clear_chat_history():
    """Clear chat history from memory and file"""
    st.session_state.messages = []
    if st.session_state.chat_history_file.exists():
        try:
            st.session_state.chat_history_file.unlink()
        except Exception:
            pass


def export_chat_history():
    """Export chat history to Markdown file"""
    if not st.session_state.messages:
        return None

    markdown_content = f"# Quantity Surveyor Chat Transcript\n\n"
    markdown_content += f"*Exported: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*\n\n"
    markdown_content += "---\n\n"

    for msg in st.session_state.messages:
        role = msg["role"].capitalize()
        content = msg["content"]
        timestamp = msg.get("timestamp", "N/A")

        markdown_content += f"**{role}** *(at {timestamp})*\n\n"
        markdown_content += f"{content}\n\n"
        markdown_content += "---\n\n"

    return markdown_content


def extract_text_from_file(file):
    """Extract text from various file types"""
    try:
        file_name = file.name
        file_type = file_name.split('.')[-1].lower()
        
        if file_type == 'txt':
            return file.getvalue().decode('utf-8')
        
        elif file_type == 'pdf':
            if PyPDF2 is None:
                return f"[PDF: {file_name}]\nNote: PyPDF2 not installed. Install with: pip install PyPDF2"
            pdf_reader = PyPDF2.PdfReader(file)
            text = ""
            for page in pdf_reader.pages:
                text += page.extract_text()
            return text
        
        elif file_type in ['xlsx', 'xls']:
            if openpyxl is None:
                return f"[Excel: {file_name}]\nNote: openpyxl not installed. Install with: pip install openpyxl"
            file.seek(0)
            wb = openpyxl.load_workbook(file)
            text = ""
            for sheet in wb.sheetnames:
                text += f"\n[Sheet: {sheet}]\n"
                ws = wb[sheet]
                for row in ws.iter_rows(values_only=True):
                    text += str(row) + "\n"
            return text
        
        elif file_type == 'csv':
            return file.getvalue().decode('utf-8')
        
        elif file_type in ['docx', 'doc']:
            return f"[Word Document: {file_name}]\nNote: Word documents require additional libraries for full text extraction."
        
        else:
            try:
                return file.getvalue().decode('utf-8')
            except:
                return f"[File: {file_name}]\nNote: This file type may require specialized processing."
    
    except Exception as e:
        return f"[Error reading file: {str(e)}]"


def get_file_summary(uploaded_files):
    """Create a summary of uploaded files for context"""
    if not uploaded_files:
        return ""
    
    summary = "\n\n📎 **Uploaded Files Context:**\n"
    for i, file in enumerate(uploaded_files, 1):
        summary += f"\n[File {i}: {file.name}]\n"
        text = extract_text_from_file(file)
        # Limit text to first 2000 characters per file to avoid token overflow
        if len(text) > 2000:
            summary += text[:2000] + "\n[...content truncated...]"
        else:
            summary += text
    
    return summary


def display_uploaded_files(uploaded_files):
    """Display uploaded files in the UI"""
    if uploaded_files:
        st.sidebar.subheader("📎 Uploaded Files")
        for i, file in enumerate(uploaded_files, 1):
            file_size = f"{len(file.getvalue()) / 1024:.1f} KB"
            st.sidebar.caption(f"{i}. {file.name} ({file_size})")


def get_groq_client(api_key):
    """Initialize Groq client with API key"""
    if not api_key:
        return None
    if len(api_key.strip()) < 10:
        return None
    try:
        return Groq(api_key=api_key.strip(), timeout=30.0)
    except Exception:
        # Fallback initialization without timeout
        try:
            return Groq(api_key=api_key.strip())
        except Exception as e:
            return None


def validate_api_key(api_key):
    """Validate API key format"""
    if not api_key:
        return False
    api_key = api_key.strip()
    if len(api_key) < 10:
        return False
    return True


def get_model_name(model_type):
    """Get Groq model name based on type (Free tier models only)"""
    if model_type == "Fast":
        return "llama-3.1-8b-instant"  # Free: Llama 3.1 8B (Fast, 560 tokens/sec)
    else:  # Detailed
        return "llama-3.3-70b-versatile"  # Free: Llama 3.3 70B (Detailed, 280 tokens/sec)


def generate_response(client, messages, model, temperature):
    """Generate streaming response from Groq API"""
    try:
        with st.chat_message("assistant"):
            response_placeholder = st.empty()
            full_response = ""

            stream = client.chat.completions.create(
                model=model,
                messages=messages,
                temperature=temperature,
                stream=True
            )

            for chunk in stream:
                if chunk.choices[0].delta.content is not None:
                    full_response += chunk.choices[0].delta.content
                    response_placeholder.markdown(full_response + "▌")

            response_placeholder.markdown(full_response)
            return full_response
    except Exception as e:
        error_msg = str(e)
        if "401" in error_msg or "invalid_api_key" in error_msg:
            st.error("❌ **API Authentication Error (401)**\n\nYour API key is invalid or expired.\n\n**Solution:**\n1. Visit https://console.groq.com/keys\n2. Get a fresh API key\n3. Paste it in the sidebar 'Groq API Key' field\n4. Try again")
        elif "400" in error_msg and ("decommissioned" in error_msg or "no longer supported" in error_msg):
            st.error("❌ **Model Decommissioned Error (400)**\n\nThis Groq model is no longer available.\n\n**The app has been updated with current models:**\n- Fast: Llama 3.1 8B\n- Detailed: Llama 3.3 70B\n\nPlease try again!")
        elif "429" in error_msg:
            st.warning("⚠️ Rate limit exceeded. Please wait a moment and try again.")
        else:
            st.error(f"Error generating response: {error_msg[:150]}")
        return None


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "chat_history_file" not in st.session_state:
    st.session_state.chat_history_file = Path("chat_history.json")
    if Path("chat_history.json").exists():
        st.session_state.messages = load_chat_history()
if "uploaded_files" not in st.session_state:
    st.session_state.uploaded_files = []


# Page configuration
st.set_page_config(
    page_title="Quantity Surveyor Assistant",
    page_icon="🏗️",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.title("🏗️ Quantity Surveyor Assistant")
st.markdown("*AI-powered assistance for quantity surveying tasks in AEC*")

# Sidebar Configuration
with st.sidebar:
    st.header("⚙️ Groq API Toolbox")
    
    # API Key Input
    st.subheader("🔑 API Configuration")
    api_key = st.text_input(
        "Groq API Key:",
        value=os.getenv("GROQ_API_KEY", ""),
        type="password",
        help="Get your free API key from https://console.groq.com"
    )
    
    # Validate and display API key status
    if api_key and api_key.strip():
        if len(api_key.strip()) < 10:
            st.error("❌ API key is too short (must be at least 10 characters)")
            st.info("Get your API key: https://console.groq.com/keys")
        elif validate_api_key(api_key):
            st.success(f"✓ API Key configured ({len(api_key.strip())} chars)")
            st.caption("API key format looks valid")
        else:
            st.error("❌ Invalid API key format")
    else:
        st.warning("⚠️ Please enter your Groq API key to continue")
        st.info("Steps:\\n1. Visit https://console.groq.com\\n2. Get your API key\\n3. Paste it above")
    
    st.divider()

    # Model Selection
    st.subheader("⚙️ Settings")
    model_type = st.radio(
        "Select Model:",
        ["Fast", "Detailed"],
        help="Free Models: Fast (Mixtral 8x7B), Detailed (Llama 3 70B)"
    )

    # Temperature Control
    temperature = st.slider(
        "Temperature:",
        min_value=0.0,
        max_value=2.0,
        value=0.3,
        step=0.1,
        help="Lower (0.0) = more consistent, Higher (2.0) = more creative"
    )

    st.divider()

    # Preset Prompts Section
    st.subheader("📋 Preset Prompts")
    st.caption("Quick-start templates for common QS tasks")

    for prompt_name, prompt_text in PRESET_PROMPTS.items():
        if st.button(f"💬 {prompt_name}", use_container_width=True):
            st.session_state.messages.append({
                "role": "user",
                "content": prompt_text,
                "timestamp": datetime.now().strftime("%H:%M:%S")
            })
            save_chat_history()
            st.rerun()

    st.divider()

    # File Upload Section
    st.subheader("📄 File Upload")
    st.caption("Upload up to 10 files (TXT, PDF, Excel, CSV)")
    uploaded_files = st.file_uploader(
        "Choose files to analyze:",
        accept_multiple_files=True,
        type=["txt", "pdf", "xlsx", "xls", "csv", "doc", "docx"],
        key="file_uploader"
    )
    
    if uploaded_files:
        st.session_state.uploaded_files = uploaded_files[:10]  # Limit to 10 files
        display_uploaded_files(st.session_state.uploaded_files)
        st.success(f"✓ {len(st.session_state.uploaded_files)} file(s) loaded")
    else:
        st.session_state.uploaded_files = []

    st.divider()

    # Tools Section
    st.subheader("🔧 Tools")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📥 Export Chat", use_container_width=True):
            export_content = export_chat_history()
            if export_content:
                st.download_button(
                    label="Download Transcript",
                    data=export_content,
                    file_name=f"qs_chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}.md",
                    mime="text/markdown",
                    use_container_width=True
                )
            else:
                st.info("No chat history to export")

    with col2:
        if st.button("🗑️ Clear Chat", use_container_width=True):
            clear_chat_history()
            st.rerun()


# Main Chat Interface
if not api_key:
    st.warning("⚠️ Groq API Key Not Configured")
    st.info("""
    To get started with Groq:

    1. **Get a free API key** from https://console.groq.com
    2. **Enter your API key** in the Groq API Toolbox (left sidebar)
    3. **Start chatting!**

    Groq offers free API access with generous rate limits for testing and development.
    """)
else:
    # Display chat history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Chat input
    if prompt := st.chat_input("Ask me anything about quantity surveying..."):
        # Add user message to history
        st.session_state.messages.append({
            "role": "user",
            "content": prompt,
            "timestamp": datetime.now().strftime("%H:%M:%S")
        })
        save_chat_history()

        # Display user message immediately
        with st.chat_message("user"):
            st.markdown(prompt)

        # Generate and stream response
        if not validate_api_key(api_key):
            st.error("❌ **API Key Error**\n\nYour API key is missing or invalid.\n\n**Steps to fix:**\n1. Visit https://console.groq.com/keys\n2. Sign in and get your API key\n3. Copy and paste it in the sidebar\n4. Try again")
        else:
            client = get_groq_client(api_key)
            if not client:
                st.error("❌ **Failed to Initialize Client**\n\nYour API key may be invalid.\n\n**Solution:**\n1. Check that your API key is correct\n2. Get a fresh key from https://console.groq.com/keys\n3. Paste it above and try again")
            else:
                model_name = get_model_name(model_type)

                # Prepare system prompt with file context
                system_prompt = QS_SYSTEM_PROMPT
                if st.session_state.uploaded_files:
                    file_context = get_file_summary(st.session_state.uploaded_files)
                    system_prompt += file_context

                # Prepare messages with system prompt
                messages = [{"role": "system", "content": system_prompt}]
                messages += [
                    {"role": m["role"], "content": m["content"]}
                    for m in st.session_state.messages
                ]

                response = generate_response(client, messages, model_name, temperature)

                if response:
                    # Add assistant response to history
                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response,
                        "timestamp": datetime.now().strftime("%H:%M:%S")
                    })
                    save_chat_history()
