import streamlit as st
import os
import json
from openai import OpenAI, APIError

# --- Page Configuration ---
st.set_page_config(
    page_title="Qwen-MT-Plus Translator",
    page_icon="🌏",
    layout="centered"
)

# --- Header ---
st.title("🌏 Qwen-MT-Plus Translator")
st.markdown("""
This tool uses Alibaba's **qwen-mt-plus** model, which supports **92 languages**. 
It handles the strict API requirements automatically, including glossary terms and domain-specific styles.
""")

# --- Sidebar: Configuration ---
with st.sidebar:
    st.header("⚙️ Configuration")
    
    # API Key Input
    api_key = st.text_input(
        "DashScope API Key", 
        type="password", 
        value=os.getenv("DASHSCOPE_API_KEY", ""),
        help="Enter your Alibaba Cloud DashScope API Key."
    )
    
    st.divider()
    
    st.info("ℹ️ Note: This model strictly forbids 'System' roles. Use the 'Context / Style' field below to set tone.")

# --- Main Interface ---

# 1. Language Selection
col1, col2 = st.columns(2)

# Expanded common languages list (The model supports 92 total)
languages = [
    "Auto", "Arabic", "Bengali", "Burmese", "Chinese", "Czech", "Dutch", 
    "English", "French", "German", "Greek", "Hebrew", "Hindi", 
    "Hungarian", "Indonesian", "Italian", "Japanese", "Khmer", "Korean", 
    "Malay", "Persian", "Polish", "Portuguese", "Romanian", "Russian", 
    "Spanish", "Swahili", "Swedish", "Tagalog", "Thai", "Turkish", 
    "Ukrainian", "Urdu", "Vietnamese"
]

with col1:
    source_lang = st.selectbox(
        "Source Language", 
        options=languages, 
        index=0,
        help="Select 'Auto' to let the model detect the language."
    )

with col2:
    target_lang = st.selectbox(
        "Target Language", 
        options=[l for l in languages if l != "Auto"], # Target cannot be Auto
        index=7 # Default to English
    )

# 2. Advanced: Glossary & Style
with st.expander("🎨 Style, Context & Glossary", expanded=True):
    # A. Domain / Style Prompt (The "System Prompt" alternative)
    st.markdown("**Context / Style**")
    domain_prompt = st.text_input(
        "Instructions for tone or domain (optional):",
        placeholder="e.g. 'Formal legal document', 'Casual slang', 'Medical report', 'Lyrics'",
        help="This maps to the 'domains' parameter. It tells the model how to style the translation."
    )

    st.divider()

    # B. Glossary
    st.markdown("**Glossary (Specific Terms)**")
    st.caption("Define specific words that should be kept as-is or translated uniquely.")
    
    if "terms" not in st.session_state:
        st.session_state.terms = []

    # Input for new term
    t_col1, t_col2, t_col3 = st.columns([2, 2, 1])
    with t_col1:
        new_source = st.text_input("Original Word", placeholder="e.g. Qwen")
    with t_col2:
        new_target = st.text_input("Translation", placeholder="e.g. Qwen")
    with t_col3:
        st.write("") # Spacer
        st.write("") # Spacer
        if st.button("Add"):
            if new_source and new_target:
                st.session_state.terms.append({"source": new_source, "target": new_target})
                st.rerun()

    # Display current terms
    if st.session_state.terms:
        st.markdown("---")
        for i, term in enumerate(st.session_state.terms):
            c1, c2, c3 = st.columns([2, 2, 1])
            with c1: st.code(term['source'], language=None)
            with c2: st.code(term['target'], language=None)
            with c3: 
                if st.button("❌", key=f"del_{i}"):
                    st.session_state.terms.pop(i)
                    st.rerun()

# 3. Input Text
# Function to clear text
def clear_text():
    st.session_state.input_text = ""

# Header with Clear button
h_col1, h_col2 = st.columns([5, 1])
with h_col1:
    st.subheader("Text to Translate")
with h_col2:
    # Adding some vertical padding to align button with subheader text
    st.write("") 
    st.button("🗑️ Clear", on_click=clear_text, help="Clear the text area below")

# Initialize session state for input_text if it doesn't exist
if "input_text" not in st.session_state:
    st.session_state.input_text = ""

user_text = st.text_area(
    "Enter text here:", 
    height=150, 
    placeholder="Type something to translate...",
    key="input_text"  # Link this widget to session state
)

# 4. Translation Logic
if st.button("🚀 Translate", type="primary"):
    if not api_key:
        st.error("Please provide a DashScope API Key in the sidebar.")
    elif not user_text:
        st.warning("Please enter some text to translate.")
    else:
        # Initialize Client
        client = OpenAI(
            api_key=api_key,
            base_url="https://dashscope-intl.aliyuncs.com/compatible-mode/v1",
        )

        # Prepare Translation Options
        opts = {
            "source_lang": source_lang.lower() if source_lang == "Auto" else source_lang,
            "target_lang": target_lang,
        }

        # Add Glossary if exists
        if st.session_state.terms:
            opts["terms"] = st.session_state.terms

        # Add Domain/Style if exists
        if domain_prompt:
            opts["domains"] = domain_prompt

        # --- DEBUG VIEW ---
        with st.expander("🔍 Debug: View Raw API Request"):
            st.code(json.dumps({
                "model": "qwen-mt-plus",
                "messages": [{"role": "user", "content": user_text}],
                "extra_body": {"translation_options": opts}
            }, indent=2), language="json")

        try:
            with st.spinner("Translating..."):
                response = client.chat.completions.create(
                    model="qwen-mt-plus",
                    messages=[
                        {
                            "role": "user",
                            "content": user_text
                        }
                    ],
                    extra_body={
                        "translation_options": opts
                    }
                )

                translated_text = response.choices[0].message.content
                
                st.subheader("Translation Result")
                st.success(translated_text)
                
                # Copy helper
                st.code(translated_text, language=None)

        except APIError as e:
            st.error(f"API Error: {e}")
            st.error("Check your API Key and ensure your account has balance.")
        except Exception as e:
            st.error(f"An unexpected error occurred: {e}")