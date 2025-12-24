# 📄 AI-Powered Bulk Resume Analyzer

An AI-driven Streamlit application that processes bulk resumes (PDF/DOCX) uploaded as a ZIP file and extracts structured candidate information into a downloadable CSV using Google Gemini (via LangChain).

### 🚀 Features

📂 Upload a ZIP file containing multiple resumes

📄 Supports PDF and DOCX formats

🤖 Uses Google Gemini (gemini-2.5-flash) for intelligent data extraction

🧠 Extracts structured fields:

Full Name :
Email :
Phone Number :
Skills :
Total Experience (years) :
Education :
Professional Summary :

📊 Displays extracted data in an interactive table

📥 Download results as a CSV file

🔒 Secure handling of API keys using .env

## 🛠️ Tech Stack

Python
Streamlit
LangChain
Google Generative AI (Gemini)
Pydantic
Pandas
PyPDF2
python-docx
dotenv

```
📁 Project Structure
ai-resume-analyzer/
│
├── app.py                  # Main Streamlit app
├── requirements.txt        # Python dependencies
├── .gitignore              # Ignored files (venv, .env, etc.)
├── .env.example            # Environment variable template
├── README.md               # Project documentation
└── sample_resumes.zip      # (Optional) Sample test data

⚙️ Setup Instructions
## 1️⃣ Clone the Repository
git clone https://github.com/your-username/ai-resume-analyzer.git
cd ai-resume-analyzer

## 2️⃣ Create a Virtual Environment
python -m venv venv


Activate it:

Windows

venv\Scripts\activate


Mac / Linux

source venv/bin/activate

## 3️⃣ Install Dependencies
pip install -r requirements.txt

## 4️⃣ Set Up Environment Variables

Create a .env file in the project root:

GOOGLE_API_KEY=your_google_gemini_api_key_here


⚠️ Do NOT push .env to GitHub

Use .env.example instead:

GOOGLE_API_KEY=

## 5️⃣ Run the Application
streamlit run app.py


The app will open in your browser 🚀

📦 Input Format

Upload a ZIP file

ZIP should contain:

.pdf and/or .docx resumes

Nested folders are supported

__MACOSX files are ignored automatically

📤 Output

Structured candidate data displayed in Streamlit

Downloadable CSV file with timestamp:

resume_analysis_YYYYMMDD_HHMMSS.csv

🔐 Security Best Practices

.env is ignored via .gitignore

API keys are never hardcoded

Virtual environment (venv/) is not pushed

Only requirements.txt is committed

🧪 Example Extracted Schema
{
  "full_name": "John Doe",
  "email": "john.doe@email.com",
  "phone": "+91-9876543210",
  "skills": ["Python", "SQL", "Machine Learning"],
  "total_experience_years": 3.5,
  "education": "B.Tech in Computer Science - XYZ University",
  "summary": "Detail-oriented data scientist with experience in ML and analytics."
}

```

## 📌 Use Cases

HR Resume Screening

Bulk Candidate Analysis

Recruitment Automation

ATS Pre-processing

Internship / Placement Projects

## 📜 License

This project is open-source and available under the MIT License.

## 🙌 Acknowledgements

Google Generative AI (Gemini)

LangChain

Streamlit Community

# ⭐ If you like this project

# Give it a ⭐ on GitHub and feel free to fork or contribute!
