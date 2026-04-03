import streamlit as st

def pdf_uploader():
    st.title("PDF Uploader")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf", accept_multiple_files=True)
    if uploaded_file is not None:
        st.write("File uploaded successfully!")
    return uploaded_file
   # You can add code here to process the PDF file as needed