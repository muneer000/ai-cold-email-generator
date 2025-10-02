# # Part 1: Import necessary tools and load the API Key
# import streamlit as st
# import os
# from dotenv import load_dotenv

# from langchain_groq import ChatGroq
# from langchain_community.document_loaders import TextLoader
# from langchain_community.embeddings import HuggingFaceEmbeddings
# from langchain.text_splitter import RecursiveCharacterTextSplitter
# from langchain.chains.combine_documents import create_stuff_documents_chain
# from langchain_core.prompts import ChatPromptTemplate
# from langchain.chains import create_retrieval_chain
# from langchain_community.vectorstores import Chroma

# # Load the secret API key from the .env file
# load_dotenv()
# groq_api_key = os.environ.get("GROQ_API_KEY")

# # Part 2: Set up the "Brain" (LLM) and "Memory" (Vector Store)

# # Define the LLM (Large Language Model) we want to use from Groq
# # We are using Llama 3, a powerful and fast model.
# llm = ChatGroq(api_key=groq_api_key, model="llama-3.1-8b-instant")

# # Define the embedding model. This turns text into numbers (vectors) so the computer can understand its meaning.
# # We are using a popular and free model from Hugging Face.
# embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")

# # Load the existing ChromaDB database from the "db" folder we created in Step 2.
# db = Chroma(persist_directory="db", embedding_function=embeddings)

# # Create a "retriever". A retriever is like a search engine for our database.
# # It finds the most relevant project from our database based on the user's query (job description).
# retriever = db.as_retriever()

# # Part 3: Create the Prompt Template (Instructions for the AI)

# # This is a template that tells the AI exactly how to write the email.
# # It has two special inputs:
# # {context}: This is where the relevant project found by the retriever will be placed.
# # {input}: This is where the user's job description will be placed.
# prompt_template = ChatPromptTemplate.from_template(
#     """
#     You are an expert at writing professional, personalized, and effective cold emails for job applications.

#     Based ONLY on the provided context (my portfolio project) and the job description, write a concise and compelling email.

#     Follow these rules:
#     1.  Start with a professional greeting.
#     2.  In the first paragraph, briefly mention the job role you are applying for and how you found it.
#     3.  In the second paragraph, connect my project from the context directly to the requirements in the job description. Explain how my experience with that project makes me a great fit.
#     4.  Keep the tone professional but friendly. Do not use overly complex words.
#     5.  End with a clear call to action (e.g., "I am eager to discuss how my skills can benefit your team.") and a professional closing.

#     Here is the context (my portfolio project):
#     {context}

#     Here is the job description:
#     {input}

#     Please generate the email now.
#     """
# )


# # Part 4: Build the LangChain "Chain" (The Assembly Line)

# # This chain connects the LLM and the prompt template. It knows how to take the user's input
# # and the retrieved documents and format them correctly for the AI.
# document_chain = create_stuff_documents_chain(llm, prompt_template)

# # This is the final chain. It connects the retriever (search engine) with the document_chain.
# # This is the complete "assembly line":
# # 1. It takes the user's input (job description).
# # 2. The retriever finds the most relevant project.
# # 3. The document_chain takes both and sends them to the LLM to get the final email.
# retrieval_chain = create_retrieval_chain(retriever, document_chain)


# # Part 5: Build the User Interface with Streamlit

# st.title("AI-Powered Cold Email Generator 🤖")
# st.write("This tool helps you write personalized emails for job applications using your portfolio.")

# # Create two columns
# col1, col2 = st.columns(2)

# with col1:
#     job_description = st.text_area("Paste the Job Description here:", height=400)

# if st.button("Generate Email"):
#     if job_description:
#         with st.spinner("Generating your personalized email... Please wait."):
#             response = retrieval_chain.invoke({"input": job_description})
            
#             # Display the result in the second column
#             with col2:
#                 st.subheader("🎉 Your Generated Email:")
#                 st.write(response["answer"])
#     else:
#         st.warning("Please paste a job description first.")





# =================================================================
# Part 1: Import necessary tools and load the API Key
# =================================================================
import streamlit as st
import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain.chains.combine_documents import create_stuff_documents_chain
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import create_retrieval_chain
from langchain_community.vectorstores import Chroma

# Load the secret API key from the .env file
load_dotenv()
groq_api_key = os.environ.get("GROQ_API_KEY")

# =================================================================
# Part 2: Caching Function for Speed Improvement
# =================================================================

@st.cache_resource
def load_models_and_db():
    llm = ChatGroq(api_key=groq_api_key, model="llama-3.1-8b-instant")
    embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
    db = Chroma(persist_directory="db", embedding_function=embeddings)
    return llm, db

llm, db = load_models_and_db()
retriever = db.as_retriever()

# =================================================================
# Part 3: Initialize Session State for History
# =================================================================
if 'history' not in st.session_state:
    st.session_state.history = []


# =================================================================
# Part 4: Build the User Interface with Streamlit
# =================================================================

st.set_page_config(page_title="AI Cold Email Generator", page_icon="🤖")

st.title("AI-Powered Cold Email Generator 🤖")
st.write("This tool helps you write personalized emails for job applications using your portfolio.")
st.divider()

# --- User Inputs ---
st.subheader("1. Your Inputs")
job_description = st.text_area("Paste the Job Description here:", height=250)

tone = st.radio(
    "Select the tone of the email:",
    ("Professional", "Friendly", "Formal"),
    horizontal=True
)

generate_button = st.button("🚀 Generate Email")
st.divider()

# --- Generated Output ---
st.subheader("2. Your Generated Email")

if generate_button:
    if job_description:
        with st.spinner("Generating your personalized email... Please wait."):
            
            prompt_template_string = f"""
            You are an expert at writing personalized and effective cold emails for job applications.
            Based ONLY on the provided context (my portfolio project) and the job description, write a concise and compelling email.
            Follow these rules:
            1.  Start with a professional greeting.
            2.  In the second paragraph, connect my project from the context directly to the requirements in the job description.
            3.  Keep the tone strictly **{tone}**.
            4.  End with a clear call to action and a professional closing.
            Here is the context (my portfolio project): {{context}}
            Here is the job description: {{input}}
            Please generate the email now.
            """
            
            prompt = ChatPromptTemplate.from_template(prompt_template_string)
            
            document_chain = create_stuff_documents_chain(llm, prompt)
            retrieval_chain = create_retrieval_chain(retriever, document_chain)
            
            response = retrieval_chain.invoke({"input": job_description})
            
            email_text = response["answer"]
            
            st.session_state.history.insert(0, {
                "job_description": job_description,
                "email": email_text
            })
            
            # Display the result using st.markdown for better text wrapping
            # THIS IS THE ONLY LINE I HAVE CHANGED
            st.markdown(email_text)

    else:
        st.warning("Please paste a job description first.")
else:
    st.info("Your generated email will appear here after you click the button.")

# =================================================================
# Part 5: Display the History
# =================================================================
st.divider()
st.subheader("📜 Generation History")

if st.session_state.history:
    for i, entry in enumerate(st.session_state.history):
        with st.expander(f"History #{i+1} - Job: {entry['job_description'][:50]}..."):
            st.text("Generated Email:")
            # Also use markdown here for consistency
            st.markdown(entry['email'])
else:
    st.info("Your past generations in this session will appear here.")