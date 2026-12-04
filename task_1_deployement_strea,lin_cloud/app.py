
import streamlit as st
from openai import OpenAI

# Page configuration
st.set_page_config(
    page_title="GenAI Chat Application",
    page_icon="🤖",
    layout="centered"
)

# Application title
st.title("🤖 Generative AI Chat Application")

st.write(
    "Welcome! Enter your question below "
    "and get an AI-generated response."
)

# Get API key from Streamlit secrets
api_key = st.secrets.get("OPENAI_API_KEY", "")

# User input
user_question = st.text_area(
    "Enter your question:",
    placeholder="Ask me anything..."
)

# Generate response
if st.button("Generate Response"):

    if not api_key:
        st.error("Please configure your OpenAI API key.")

    elif not user_question.strip():
        st.warning("Please enter a question first.")

    else:
        try:
            client = OpenAI(api_key=api_key)

            with st.spinner("Generating response..."):

                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {
                            "role": "user",
                            "content": user_question
                        }
                    ]
                )

                answer = response.choices[0].message.content

            st.success("Response generated successfully!")
            st.subheader("AI Response")
            st.write(answer)

        except Exception as e:
            st.error(f"An error occurred: {e}")
