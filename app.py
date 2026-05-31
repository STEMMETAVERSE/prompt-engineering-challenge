import streamlit as st
from huggingface_hub import InferenceClient
HF_TOKEN = st.secrets["HF_TOKEN"]
client = InferenceClient(token=HF_TOKEN)
st.title("🎯 Prompt Engineering Challenge")
question = st.text_input("Topic")
style = st.radio(
    "Prompt Style",
    [
        "Basic",
        "Student",
        "Teacher"
    ]
)
if st.button("Generate"):
    if style == "Basic":
        prompt = f"Explain {question}"
    elif style == "Student":
        prompt = f"""
Explain {question}
to a 10 year old.
"""
    else:
        prompt = f"""
You are a teacher.
Explain {question}
Include:
- summary
- example
- quiz question
"""
    response = client.chat.completions.create(
        model="meta-llama/Llama-3.2-1B-Instruct",
        messages=[
            {"role":"user","content":prompt}
        ],
        max_tokens=250
    )
    st.write(
        response.choices[0].message.content
    )
