Qwen-MT-Plus Translator 🌏

A dedicated Streamlit web interface for Alibaba Cloud's Qwen-MT-Plus model.

This tool is designed to handle the specific API constraints of qwen-mt-plus (which strictly rejects standard "System" prompts) by providing a UI for specialized translation parameters like Glossaries and Domain Styles.

Features

Strict Role Management: Automatically prevents the common "Role must be in [user, assistant]" error by handling API message structures correctly.

92+ Languages: Support for a vast range of languages including Burmese, English, Chinese, Spanish, and more.

Custom Glossaries: Define specific terms (e.g., brand names like "Qwen") to ensure they are translated correctly or kept as-is.

Context/Style Control: Set the tone (e.g., "Formal", "Medical", "Slang") using the model's native domains parameter.

Debug Mode: View the raw JSON payload being sent to the API for learning or debugging purposes.

Secure: API Key input is masked and supports environment variables.

Prerequisites

Python 3.8 or higher

An Alibaba Cloud DashScope API Key (Get one here)

Installation

Clone or Download the repository containing qwen_translator.py.

Install dependencies:

pip install -r requirements.txt


Usage

Run the application using Streamlit:

streamlit run qwen_translator.py


This will open the tool in your default web browser (usually at http://localhost:8501).

Configuration

Setting the API Key

You have two options to provide your DashScope API Key:

Environment Variable (Recommended for frequent use):
Set the DASHSCOPE_API_KEY variable in your terminal before running the app.

Mac/Linux: export DASHSCOPE_API_KEY="sk-..."

Windows (CMD): set DASHSCOPE_API_KEY="sk-..."

Windows (PowerShell): $env:DASHSCOPE_API_KEY="sk-..."

UI Input:
Paste your key directly into the sidebar password field when the app launches.

Using Glossaries

Expand the "Style, Context & Glossary" section.

Enter the Original Word and the desired Translation.

Click Add.

The model will now strictly follow this rule during translation.

Setting Context/Style

The qwen-mt-plus model does not accept instructions like "You are a helpful assistant." Instead, use the Context / Style field to specify the domain:

Examples: "Medical", "Legal", "E-commerce", "Oral", "Subtitle".

Troubleshooting

Error: "Role must be in [user, assistant]": This usually happens if you try to use this model with generic chat tools. This tool fixes this issue automatically.

API Error: Ensure your API key is correct and that your Alibaba Cloud account has a valid balance or active free tier.

Deploy to Streamlit Cloud

This app is ready for Streamlit Cloud.

Push to GitHub: Ensure qwen_translator.py and requirements.txt are in your repository.

Deploy: Connect your GitHub account to Streamlit Cloud and select this repository.

API Key: Once deployed, you can securely paste your API Key into the sidebar for each session.