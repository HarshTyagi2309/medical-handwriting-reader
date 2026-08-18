# 🏥 Medical Handwriting Reader

An AI-powered medical handwriting recognition application that converts handwritten medical documents into clear, readable digital text using multimodal AI.

## 📌 Project Overview

Doctors often use handwritten prescriptions and medical notes that can be difficult to read because of handwriting styles, abbreviations, image quality, and medical terminology.

The **Medical Handwriting Reader** is designed to assist in digitizing handwritten medical documents. The user uploads a handwritten medical document, and the application uses a multimodal AI model to analyze the image and extract the available medical information into a readable format.

> **Note:** This application is an AI-assisted information extraction tool. It is not intended to replace a qualified medical professional or make autonomous medical decisions.

---

## 🎯 Objectives

* Convert handwritten medical documents into readable digital text
* Extract relevant medical information from handwritten content
* Improve accessibility and readability of medical notes
* Reduce manual transcription effort
* Provide an AI-assisted workflow for digitizing medical documents

---

## 🔄 System Workflow

```text
Handwritten Medical Document
            │
            ▼
       Image Upload
            │
            ▼
     Image Processing
            │
            ▼
      AI / Vision Model
            │
            ▼
   Handwriting Recognition
            │
            ▼
 Medical Information Extraction
            │
            ▼
       Response Processing
            │
            ▼
      Readable Output
            │
            ▼
        Streamlit UI
```

---

## 🤖 AI Pipeline

The core of the application uses a **pretrained multimodal AI model** capable of understanding both visual and textual information.

The application provides:

1. The handwritten medical document as an image
2. A task-specific prompt describing the information to extract
3. Instructions to avoid unsupported assumptions when handwriting is unclear

The model analyzes the document and returns the extracted information, which is then processed and displayed by the application.

### Example

A handwritten prescription containing:

```text
Amlodipine 5 mg
Once daily
```

can be converted into a readable representation such as:

```text
Medicine: Amlodipine
Dosage: 5 mg
Frequency: Once daily
```

---

## 🧠 Prompt Engineering

Prompt engineering is used to guide the AI model toward the required medical information.

The extraction instructions can include fields such as:

* Medicine name
* Dosage
* Frequency
* Duration
* Instructions
* Other clearly identifiable medical information

The system is also instructed to avoid guessing when handwriting is ambiguous.

This is important because handwritten medical documents can contain unclear characters, abbreviations, and overlapping text.

---

## 🛠️ Technology Stack

| Technology           | Purpose                             |
| -------------------- | ----------------------------------- |
| Python               | Core application logic              |
| Streamlit            | User interface                      |
| Multimodal AI        | Handwriting and image understanding |
| Python Imaging Tools | Image handling/preprocessing        |
| Git                  | Version control                     |
| GitHub               | Source code management              |

---

## 📁 Project Structure

```text
medical-handwriting-reader/
│
├── abc.py
├── requirements.txt
├── .gitignore
└── README.md
```

### `abc.py`

Main application file containing the application workflow, AI integration, and Streamlit interface.

### `requirements.txt`

Contains the Python dependencies required to run the project.

### `.gitignore`

Prevents sensitive and unnecessary files such as environment variables, virtual environments, and Python cache files from being committed.

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/HarshTyagi2309/medical-handwriting-reader.git
```

### 2. Open the project

```bash
cd medical-handwriting-reader
```

### 3. Create a virtual environment

Windows:

```bash
python -m venv venv
```

Activate it:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 🔐 Environment Variables

API credentials should **never be hardcoded** in the source code or committed to GitHub.

Create a `.env` file locally:

```text
API_KEY=your_api_key_here
```

Use the environment variable expected by the application.

> Never upload `.env` to GitHub.

---

## ▶️ Run the Application

Start the Streamlit application with:

```bash
streamlit run abc.py
```

The application will open in the browser.

---

## 🖥️ Application Flow

```text
1. Open the application
        ↓
2. Upload handwritten medical document
        ↓
3. Application processes the image
        ↓
4. AI analyzes the document
        ↓
5. Medical information is extracted
        ↓
6. Extracted information is displayed
```

---

## ⚠️ Current Limitations

Handwritten medical document recognition is challenging because accuracy can be affected by:

* Poor image quality
* Blurred photographs
* Low resolution
* Unusual handwriting styles
* Medical abbreviations
* Overlapping handwriting
* Partially visible text
* Ambiguous characters

AI-generated information should therefore be **reviewed by a qualified professional before being used for clinical purposes**.

---

## 🚀 Future Improvements

The project can be extended with:

* Advanced image preprocessing
* Image upscaling and enhancement
* Deskewing and noise removal
* Structured JSON output
* Field-level confidence scores
* Evidence/source highlighting
* Medical terminology validation
* Human-in-the-loop verification
* Patient record database
* FastAPI backend
* Authentication and authorization
* Audit logging
* FHIR-compatible healthcare data
* Automated evaluation dataset
* Langfuse-based LLM tracing and evaluation
* Docker-based deployment

---

## 🔬 Accuracy Evaluation

For a production-oriented version, accuracy should be measured using a verified dataset of handwritten medical documents.

Instead of measuring only complete-text similarity, evaluation can be performed at the field level:

```text
Medicine Name Accuracy
        +
Dosage Accuracy
        +
Frequency Accuracy
        +
Instruction Accuracy
        +
Overall Extraction Accuracy
```

This allows the system's strengths and failure cases to be identified more precisely.

---

## 🔒 Security & Privacy

Medical information can contain sensitive data.

A production implementation should include:

* Secure API key management
* Encryption in transit and at rest
* Authentication
* Authorization
* Access control
* Audit logging
* Data retention policies
* Removal/anonymization of personally identifiable information where appropriate

For development and demonstration, only synthetic or appropriately authorized medical documents should be used.

---

## 📈 Project Vision

The long-term vision is to evolve the application from a simple handwriting reader into an **AI-assisted medical document digitization system**.

```text
Medical Document
       ↓
Image Understanding
       ↓
Medical Information Extraction
       ↓
Validation
       ↓
Human Review
       ↓
Structured Clinical Data
```

The objective is to assist healthcare professionals with documentation and digitization while keeping **human verification in the loop**.

---

## 👨‍💻 Author

**Harsh Tyagi**

AI / ML Engineer

---

## ⭐ Key Learning Areas

This project demonstrates practical experience with:

* Multimodal AI
* Computer Vision
* OCR / handwriting recognition
* Prompt Engineering
* LLM API Integration
* Structured Information Extraction
* Python
* Streamlit
* Git & GitHub
* Healthcare AI concepts
* AI system reliability and validation
