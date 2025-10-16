import streamlit as st
from typing import Generator
from groq import Groq
from datetime import datetime, timedelta
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def generate_chat_responses(chat_completion) -> Generator[str, None, None]:
    """Yield chat response content from the Groq API response."""
    for chunk in chat_completion:
        if chunk.choices[0].delta.content:
            yield chunk.choices[0].delta.content

def getFileContent(file_path):
    with open(file_path, 'r') as file:
        file_contents = file.read()
    return file_contents

def display_image(image_path):
    st.image(image_path, width=400)

st.set_page_config(page_icon="💬", layout="wide", page_title="EduBuddy - Your AI Learning Companion")

# Sidebar Information
st.sidebar.markdown("""
# EduBuddy

Welcome to **EduBuddy**, your AI-powered educational assistant designed to help students in school to excel in their studies. Our intelligent learning platform provides personalized support across a wide range of subjects.

**With EduBuddy, Students can:**

- **Ask Questions & Understand Concepts**
- **Engage Interactively**
- **Create Exam & Lesson Plans**
- **Practice Problems**
- **Study Tips**
- **Project & Research Guidance**
- **Presentation Skills**
- **Note-Taking Techniques**
- **Stress Management**
- **Goal Setting**

Our AI-driven technology ensures that each student receives relevant, age-appropriate assistance, fostering a positive learning experience. Whether it's homework help, test preparation, or a deeper understanding of classroom material, EduBuddy is here to support and enhance every student's educational journey.

""")


# Usage example
image_path = "logo.png"  # Replace with the path to your image
display_image(image_path)

st.subheader("EduBuddy - Your AI Learning Companion", anchor=False, divider="rainbow")

col1, col2 = st.columns(2)
# Option to select the Class. Once the Class is Selected, chat history will be deleted.
if "selected_classoption" not in st.session_state:
    st.session_state.selected_classoption = None
classoptions = ['Class-5', 'Class-6', 'Class-7', 'Class-8', 'Class-9', 'Class-10']
with col1:
    selected_classoption = st.selectbox(
        "Class:",
        options=classoptions,
        index=0,  # Default to Class-7
        help=f"Select your Class or Grade level. The AI Assistant will tailor its responses based on the class/grade you choose."
    )
# Detect model change and clear chat history if model has changed
if st.session_state.selected_classoption != selected_classoption:
    st.session_state.messages = []
    st.session_state.selected_classoption = selected_classoption

# Option to select the Subject.
if "selected_subjectoption" not in st.session_state:
    st.session_state.selected_subjectoption = None
subjectoptions = ['General Questions', 'English', 'Mathematics', 'Biology', 'Physics', 'Chemistry', 'Computer Science', 'Economics', 'Geography', 'History']
with col2:
    selected_subjectoption = st.selectbox(
        "Subject:",
        options=subjectoptions,
        index=0,  # Default to English
        help=f"Select the Subject you need help with. The AI Assistant will provide responses relevant to the selected Subject."
    )

# Initialize chat history in session state if not already present
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat messages from history on app rerun
for message in st.session_state.messages:
    avatar = '🤖' if message["role"] == "assistant" else '👨‍💻'
    with st.chat_message(message["role"], avatar=avatar):
        st.markdown(message["content"])

if prompt := st.chat_input("Please type your query here ..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user", avatar='👨‍💻'):
        st.markdown(prompt)

    # Here is the System Prompt
    system_prompt = getFileContent("systemprompt.txt")

    # Fetch response from Groq API
    try:
        llm_input = f"Class selected is: "+str(selected_classoption)+"\n\nSubject selected is: " + str(selected_subjectoption)+"\n\nPrevious Conversation is: " + str(st.session_state.messages) + "\n\nQuery is: " + prompt
        chat_completion = client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": llm_input},
            ],
            model="llama-3.1-8b-instant", # "llama-3.3-70b-versatile" is bigger model for better accuracy of responses.
            stream=True,
        )

        # Collect the response parts
        response_parts = []
        for chunk in chat_completion:
            if chunk.choices[0].delta.content:
                response_parts.append(chunk.choices[0].delta.content)

        # Combine the response parts into a single string
        full_response = ''.join(response_parts)

        # Display the full response
        with st.chat_message("assistant", avatar="🤖"):
            st.markdown(full_response)

    except Exception as e:
        st.error(e, icon="🚨")
        full_response = "Sorry, an error occurred while generating the response."

    # Append the full response to session_state.messages
    st.session_state.messages.append({"role": "assistant", "content": full_response})

# Styling
st.markdown("""
    <style>
        .reportview-container {
            margin-top: -1em;
        }
        #MainMenu {
            visibility: hidden;
        }
        footer {
            visibility: hidden;
        }
        .stDeployButton {
            display: none;
        }
        #stDecoration {
            display: none;
        }
    </style>
""", unsafe_allow_html=True)
