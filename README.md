# AI-Driven Document Workflow

A document processing application designed to automate document classification, information extraction, summarization, routing, and review through an interactive Streamlit dashboard.

## Overview

Businesses handle large volumes of documents, including invoices, purchase orders, contracts, and customer support requests. Manually processing these documents can be time-consuming and inefficient.

AI-Driven Document Workflow demonstrates an automated approach to organizing and processing business documents. It provides a centralized dashboard where users can upload documents, view processing results, identify documents requiring human review, and download reports.

## Key Features

- **Multiple Document Upload:** Upload PDF and TXT documents.
- **Document Classification:** Automatically categorize documents using predefined rules.
- **Information Extraction:** Extract relevant business details from documents.
- **Document Summarization:** Generate concise document summaries.
- **Automated Routing:** Route documents based on processing rules.
- **Human Review Management:** Identify documents requiring manual verification.
- **Interactive Dashboard:** View document statistics and processing results.
- **Report Generation:** Download processed information in Excel and CSV formats.

## Technologies Used

- Python
- Pandas
- NumPy
- Streamlit
- PyPDF
- XlsxWriter

## Workflow Architecture

1. Document Upload
2. Text Extraction
3. Document Classification
4. Business Information Extraction
5. Document Summarization
6. Document Routing
7. Human Review
8. Report Generation

## Project Structure

```text
AI-Driven-Document-Workflow/
│
├── app.py
├── src/
│   ├── main.py
│   ├── extract.py
│   ├── classify.py
│   ├── summarize.py
│   ├── route.py
│   ├── review.py
│   └── generate_sample_documents.py
│
├── sample_documents/
├── output_examples/
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/ananyarastogi0989/AI-Driven-Document-Workflow.git
```

### 2. Navigate to the project directory

```bash
cd AI-Driven-Document-Workflow
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

Ensure the requirements include:

```text
streamlit
pypdf
pandas
numpy
XlsxWriter
```

### 6. Run the application

```bash
streamlit run app.py
```

Open the dashboard at:

`http://localhost:8501`

## Sample Documents

The application supports processing different types of business documents:

- Invoices
- Purchase Orders
- Contracts
- Customer Support Requests
- General Documents

Users can upload their own text-based PDF and TXT files for processing. Scanned PDFs may require OCR for text extraction.

## My Contributions

- Developed an interactive Streamlit dashboard to provide a user-friendly interface for document processing.
- Implemented PDF and TXT document upload functionality.
- Integrated the document-processing pipeline with the dashboard.
- Implemented dashboard views for processed documents and human review queues.
- Added document statistics and visual summaries for monitoring processing results.
- Implemented Excel and CSV report download functionality.
- Tested the workflow using sample business documents and verified processing outputs.

## Future Enhancements

- Integrate Large Language Models (LLMs) for more advanced document understanding.
- Add OCR support for scanned documents.
- Introduce database integration for persistent document storage.
- Implement user authentication and role-based access.
- Deploy the application for enterprise use.

## Project Attribution

The underlying document-processing workflow builds upon the original project by Lignum Automation. This repository includes additional dashboard and document-upload functionality.

Original project: https://github.com/Lignum-automation/ai-document-processing-workflow

---

**Developed by Ananya Rastogi**