import streamlit as st
import os
from groq import Groq

st.set_page_config(page_title="Groq Model Comparison", layout="wide")

AVAILABLE_MODELS = [
    "llama-3.3-70b-versatile",
    "llama-3.1-8b-instant",
    "openai/gpt-oss-120b",
    "openai/gpt-oss-20b",
    "mixtral-8x7b-32768",
    "llama-3.2-1b-preview",
    "llama-3.2-3b-preview",
    "llama-3.2-11b-vision-preview",
    "llama-3.2-90b-vision-preview",
]

def initialize_session_state():
    if "mode" not in st.session_state:
        st.session_state.mode = "single"
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "messages_left" not in st.session_state:
        st.session_state.messages_left = []
    if "messages_right" not in st.session_state:
        st.session_state.messages_right = []
    if "api_key" not in st.session_state:
        st.session_state.api_key = ""
    if "show_landing" not in st.session_state:
        st.session_state.show_landing = True

def get_groq_response(client, messages, model, temperature, max_tokens):
    try:
        chat_completion = client.chat.completions.create(
            messages=messages,
            model=model,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"

def render_chat_interface(messages_key, model_key, temp_key, max_tokens_input_key, top_k_key, col=None):
    if col:
        with col:
            st.subheader("Model Configuration")
            
            model = st.selectbox(
                "Select Model",
                AVAILABLE_MODELS,
                key=model_key
            )
            
            col1, col2 = st.columns(2)
            with col1:
                temperature = st.slider(
                    "Temperature",
                    min_value=0.0,
                    max_value=1.0,
                    value=0.7,
                    step=0.01,
                    key=temp_key
                )
                max_tokens_input = st.number_input(
                    "Max Tokens",
                    min_value=1,
                    max_value=8000,
                    value=1024,
                    step=1,
                    key=max_tokens_input_key
                )
            
            with col2:
                top_k = st.slider(
                    "Top K",
                    min_value=1,
                    max_value=100,
                    value=50,
                    step=1,
                    key=top_k_key,
                    help="Note: Top K may not be supported by all models"
                )
            
            st.divider()
            
            for message in st.session_state[messages_key]:
                with st.chat_message(message["role"]):
                    st.markdown(message["content"])
    else:
        st.subheader("Model Configuration")
        
        model = st.selectbox(
            "Select Model",
            AVAILABLE_MODELS,
            key=model_key
        )
        
        col1, col2 = st.columns(2)
        with col1:
            temperature = st.slider(
                "Temperature",
                min_value=0.0,
                max_value=1.0,
                value=0.7,
                step=0.01,
                key=temp_key
            )
            max_tokens_input = st.number_input(
                "Max Tokens",
                min_value=1,
                max_value=8000,
                value=1024,
                step=1,
                key=max_tokens_input_key
            )
        
        with col2:
            top_k = st.slider(
                "Top K",
                min_value=1,
                max_value=100,
                value=50,
                step=1,
                key=top_k_key,
                help="Note: Top K may not be supported by all models"
            )
        
        st.divider()
        
        for message in st.session_state[messages_key]:
            with st.chat_message(message["role"]):
                st.markdown(message["content"])
    
    return model, temperature, max_tokens_input, top_k

def show_landing_page():
    st.markdown("""
        <style>
        .landing-container {
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            padding: 50px 20px;
            text-align: center;
        }
        .logo-container {
            margin-bottom: 30px;
        }
        .company-name {
            font-size: 24px;
            color: #666;
            margin-top: 20px;
            margin-bottom: 40px;
        }
        .key-input-container {
            max-width: 500px;
            width: 100%;
            margin: 0 auto;
        }
        </style>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown('<div class="landing-container">', unsafe_allow_html=True)
        
        if os.path.exists("logo.png"):
            st.image("logo.png", width=200)
        else:
            st.title("🤖 Groq Model Comparison")
        
        st.markdown('<p class="company-name">An App by <strong>Webvoid Technologies Private Limited</strong></p>', unsafe_allow_html=True)
        
        st.markdown('<div class="key-input-container">', unsafe_allow_html=True)
        
        api_key = st.text_input(
            "Enter your Groq API Key",
            type="password",
            placeholder="sk-...",
            help="Get your API key from https://console.groq.com/keys"
        )
        
        col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
        with col_btn2:
            if st.button("Start Chat", use_container_width=True, type="primary"):
                if api_key:
                    st.session_state.api_key = api_key
                    st.session_state.show_landing = False
                    st.rerun()
                else:
                    st.error("Please enter your API key")
        
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.divider()
        st.caption("Powered by Groq | Fast AI Inference")

def main():
    initialize_session_state()
    
    if st.session_state.show_landing:
        show_landing_page()
        return
    
    st.title("🤖 Groq Model Comparison Tool")
    
    api_key = st.session_state.api_key
    
    if not api_key:
        st.session_state.show_landing = True
        st.rerun()
        return
    
    client = Groq(api_key=api_key)
    
    st.sidebar.markdown("### Webvoid Technologies")
    st.sidebar.caption("Groq Model Comparison Tool")
    st.sidebar.divider()
    
    mode_button = st.sidebar.button("🔄 Toggle Compare Mode", use_container_width=True)
    
    if mode_button:
        st.session_state.mode = "compare" if st.session_state.mode == "single" else "single"
        st.rerun()
    
    st.sidebar.info(f"Current Mode: **{st.session_state.mode.upper()}**")
    
    if st.sidebar.button("🔑 Change API Key", use_container_width=True):
        st.session_state.show_landing = True
        st.rerun()
    
    if st.session_state.mode == "single":
        st.header("Single Chat Mode")
        
        model, temperature, max_tokens, top_k = render_chat_interface(
            "messages", "model_single", "temp_single", "max_tokens_input_single", "top_k_single"
        )
        
        if prompt := st.chat_input("Enter your message"):
            st.session_state.messages.append({"role": "user", "content": prompt})
            
            with st.chat_message("user"):
                st.markdown(prompt)
            
            with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                    response = get_groq_response(
                        client,
                        st.session_state.messages,
                        model,
                        temperature,
                        max_tokens
                    )
                    st.markdown(response)
            
            st.session_state.messages.append({"role": "assistant", "content": response})
            st.rerun()
    
    else:
        st.header("Compare Mode")
        
        col_left, col_right = st.columns(2)
        
        with col_left:
            st.subheader("🔵 Model 1")
            model_left, temp_left, max_tokens_left, top_k_left = render_chat_interface(
                "messages_left", "model_left", "temp_left", "max_tokens_input_left", "top_k_left", col_left
            )
        
        with col_right:
            st.subheader("🟢 Model 2")
            model_right, temp_right, max_tokens_right, top_k_right = render_chat_interface(
                "messages_right", "model_right", "temp_right", "max_tokens_input_right", "top_k_right", col_right
            )
        
        if prompt := st.chat_input("Enter your message to compare models"):
            st.session_state.messages_left.append({"role": "user", "content": prompt})
            st.session_state.messages_right.append({"role": "user", "content": prompt})
            
            with st.spinner("Getting responses from both models..."):
                response_left = get_groq_response(
                    client,
                    st.session_state.messages_left,
                    model_left,
                    temp_left,
                    max_tokens_left
                )
                
                response_right = get_groq_response(
                    client,
                    st.session_state.messages_right,
                    model_right,
                    temp_right,
                    max_tokens_right
                )
            
            st.session_state.messages_left.append({"role": "assistant", "content": response_left})
            st.session_state.messages_right.append({"role": "assistant", "content": response_right})
            st.rerun()
    
    if st.sidebar.button("🗑️ Clear Chat History", use_container_width=True):
        st.session_state.messages = []
        st.session_state.messages_left = []
        st.session_state.messages_right = []
        st.rerun()

if __name__ == "__main__":
    main()
