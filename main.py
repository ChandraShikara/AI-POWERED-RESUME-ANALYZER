import streamlit as st
import pandas as pd
import zipfile
import io
import os
from datetime import datetime
from PyPDF2 import PdfReader
from docx import Document
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from pydantic import BaseModel, Field
from typing import List
from dotenv import load_dotenv

load_dotenv()

class ResumeSchema(BaseModel):
    full_name: str = Field(description="The candidate's full name")
    email: str = Field(description="The email address")
    phone: str = Field(description="The contact phone number")
    skills: List[str] = Field(description="A list of top technical and soft skills")
    total_experience_years: float = Field(description="Total years of work experience as a number")
    education: str = Field(description="Highest degree and university name")
    summary: str = Field(description="A 2-sentence professional summary of the candidate")

def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""
    for page in reader.pages:
        text += page.extract_text() or ""
    return text

def extract_text_from_docx(file):
    doc = Document(file)
    return "\n".join([para.text for para in doc.paragraphs])

st.set_page_config(page_title="AI Resume Analyzer", layout="wide")
st.title("📄 AI-Powered Bulk Resume Analyzer")
st.markdown("Upload a ZIP folder containing PDF or DOCX resumes to extract structured data into a CSV.")

if not os.getenv("GOOGLE_API_KEY"):
    st.error("⚠️ GOOGLE_API_KEY not found in .env file!")
    st.stop()

uploaded_zip = st.file_uploader("Upload Resumes (ZIP format)", type="zip")

if uploaded_zip:
    all_extracted_data = []
    
    with zipfile.ZipFile(uploaded_zip, 'r') as z:
   
        file_list = [f for f in z.namelist() if f.endswith(('.pdf', '.docx')) and not f.startswith('__MACOSX')]
        
        if not file_list:
            st.warning("No PDF or DOCX files found in the ZIP.")
        else:
            st.info(f"Found {len(file_list)} resumes. Starting extraction...")
            
            llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash", temperature=0)
            structured_llm = llm.with_structured_output(ResumeSchema)

            progress_bar = st.progress(0)
            
            for i, filename in enumerate(file_list):
                with z.open(filename) as f:
                  
                    if filename.endswith('.pdf'):
                        raw_text = extract_text_from_pdf(f)
                    else:
                       
                        docx_file = io.BytesIO(f.read())
                        raw_text = extract_text_from_docx(docx_file)
                    
                    try:
                        response = structured_llm.invoke(f"Extract details from this resume text:\n\n{raw_text}")
                        
                        data_dict = response.dict()
                        data_dict['source_file'] = filename
                        all_extracted_data.append(data_dict)
                    except Exception as e:
                        st.error(f"Error processing {filename}: {e}")
                
                progress_bar.progress((i + 1) / len(file_list))

            if all_extracted_data:
                df = pd.DataFrame(all_extracted_data)
                
                cols = ['source_file'] + [c for c in df.columns if c != 'source_file']
                df = df[cols]
                
                st.success("✅ Extraction Complete!")
                st.subheader("Data Preview")
                st.dataframe(df)

                csv_buffer = io.StringIO()
                df.to_csv(csv_buffer, index=False)
                csv_data = csv_buffer.getvalue()
                
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                st.download_button(
                    label="📥 Download Structured CSV",
                    data=csv_data,
                    file_name=f"resume_analysis_{timestamp}.csv",
                    mime="text/csv"
                )