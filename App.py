import streamlit as st
from groq import Groq
from pypdf import PdfReader

# Configure the web page layout
st.set_page_config(page_title="Free AI Platform", layout="centered")
st.title("📄 Free AI Knowledge Platform")
st.write("Upload a document and ask the AI questions about it for free!")

# Sidebar for secure API key entry
with st.sidebar:
    st.header("Setup")
    groq_api_key = st.text_input("Enter your Groq API Key:", type="password")
    st.info("Get a free key from https://groq.com")

# Document uploader component
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])

# Session state استعمال کر رہے ہیں تاکہ ٹیکسٹ بار بار لوڈ نہ ہو
if "document_text" not  in st.session_state:
    st.session_state.document_text = ""

# Extract text if a file is uploaded
if uploaded_file is not None and st.session_state.document_text == "":
    with st.spinner("Processing document... Please wait."):
        reader = PdfReader(uploaded_file)
        text_content = ""
        for page in reader.pages:
            text = page.extract_text()
            if text:
                text_content += text + "\n"
        st.session_state.document_text = text_content
        st.success("Document processed successfully!")

# Chat interface section
st.divider()
user_question = st.text_input("Ask something about your document:")

if user_question:
    if not groq_api_key:
        st.error("Please add your Groq API key in the sidebar to proceed.")
    elif not st.session_state.document_text:
        st.warning("Please upload a PDF document first.")
    else:
        try:
            with st.spinner("AI is thinking..."):
                # Initialize the free Groq client
                client = Groq(api_key=groq_api_key)
                
                # Construct a prompt blending the document context and user query
                system_prompt = "You are a helpful assistant. Use the provided context to answer the user question."
                full_prompt = f"Context from document:\n{st.session_state.document_text[:8000]}\n\nQuestion: {user_question}"
                
                # Request inference from the open-source Llama model via Groq
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": full_prompt}
                    ],
                    temperature=0.3
                )
                
                # Display response
                st.subheader("AI Response:")
                st.write(completion.choices[0].message.content)
                
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
                              import streamlit as st
from groq import Groq
from pypdf import PdfReader

# Configure the web page layout
st.set_page_config(page_title="Free AI Platform", layout="centered")
st.title("📄 Free AI Knowledge Platform")
st.write("Upload a document and ask the AI questions about it for free!")

# Sidebar for secure API key entry
with st.sidebar:
    st.header("Setup")
    groq_api_key = st.text_input("Enter your Groq API Key:", type="password")
    st.info("Get a free key from ://groq.com")

# Document uploader component
uploaded_file = st.file_uploader("Upload a PDF file", type=["pdf"])
document_text = ""

# Extract text if a file is uploaded
if uploaded_file is not None:
    reader = PdfReader(uploaded_file)
    for page in reader.pages:
        text = page.extract_text()
        if text:
            document_text += text + "\n"
    st.success("Document processed successfully!")

# Chat interface section
st.divider()
user_question = st.text_input("Ask something about your document:")

if user_question:
    if not groq_api_key:
        st.error("Please add your Groq API key in the sidebar to proceed.")
    else:
        try:
            # Initialize the free Groq client
            client = Groq(api_key=groq_api_key)
            
            # Construct a prompt blending the document context and user query
            system_prompt = "You are a helpful assistant. Use the provided context to answer the user question."
            full_prompt = f"Context from document:\n{document_text[:8000]}\n\nQuestion: {user_question}"
            
            # Request inference from the open-source Llama model via Groq
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": full_prompt}
                ],
                temperature=0.3
            )
            
            # Display response
            st.subheader("AI Response:")
            st.write(completion.choices[0].message.content)
            
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
          import streamlit as st
from groq import Groq

# 1. پیج کی سیٹنگ اور ٹائٹل
st.set_page_config(page_title="My Personal AI", layout="centered")
st.title("🤝 میرا اپنا پرسنل اے آئی (AI)")
st.write("یہ میرا بنایا ہوا اے آئی اسسٹنٹ ہے جو ہر مشکل کام میں آپ کی مدد کرے گا!")

# 2. سائیڈ بار میں اے پی آئی کی (API Key) کا سیٹ اپ
with st.sidebar:
    st.header("سیٹ اپ")
    groq_api_key = st.text_input("Enter Groq API Key:", type="password")

# 3. چیٹ ہسٹری (Chat History) کو محفوظ رکھنے کا طریقہ
if "messages" not in st.session_state:
    st.session_state.messages = []

# پرانی تمام باتوں کو اسکرین پر دکھانا
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# 4. یوزر سے ان پٹ (سوال) لینا
if user_input := st.chat_input("یہاں اپنا سوال لکھیں..."):
    
    # صارف کا سوال اسکرین پر دکھانا اور میموری میں سیو کرنا
    with st.chat_message("user"):
        st.markdown(user_input)
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    if not groq_api_key:
        st.error("براہ کرم سائیڈ بار میں اپنی Groq API Key درج کریں۔")
    else:
        try:
            with st.spinner("اے آئی سوچ رہا ہے..."):
                client = Groq(api_key=groq_api_key)
                
                # یہاں ہم نے AI کا کردار (Persona) سیٹ کیا ہے جو میری طرح بات کرے گا
                system_prompt = (
                    "آپ ایک انتہائی باادب، مخلص اور زبردست اسسٹنٹ ہیں۔ "
                    "آپ کا کام صارف کے مسائل کو بہت ہی احترام اور اپنائیت کے ساتھ حل کرنا ہے۔ "
                    "آپ ہمیشہ اردو یا رومن اردو میں جواب دیتے ہیں اور مشکل چیزوں کو آسان کر کے سمجھاتے ہیں۔"
                )
                
                # گفتگو کی پوری ہسٹری ماڈل کو بھیجنا تاکہ اسے پرانی بات یاد رہے
                model_messages = [{"role": "system", "content": system_prompt}]
                for msg in st.session_state.messages:
                    model_messages.append({"role": msg["role"], "content": msg["content"]})
                
                # Groq API کے ذریعے جواب حاصل کرنا
                completion = client.chat.completions.create(
                    model="llama-3.3-70b-versatile",
                    messages=model_messages,
                    temperature=0.5
                )
                
                response = completion.choices[0].message.content
                
                # اے آئی کا جواب اسکرین پر دکھانا اور میموری میں سیو کرنا
                with st.chat_message("assistant"):
                    st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
                
        except Exception as e:
            st.error(f"کوئی مسئلہ آ گیا ہے: {str(e)}")
          
