
# AI-Driven Document Workflow

A Python-based document processing application with a Streamlit dashboard that helps automate document classification, information extraction, summarization, routing, and human review.

## Overview

Organizations handle different types of documents every day, such as invoices, purchase orders, contracts, and customer support requests.

Manually reviewing and organizing these documents can be time-consuming. This project demonstrates a workflow that processes documents and helps organize them into appropriate categories and review queues.

The application also includes a Streamlit dashboard for uploading and viewing documents.

## Features

- Upload documents in PDF and TXT formats.
- Automatically classify documents using predefined rules.
- Extract relevant business information.
- Generate document summaries.
- Route documents according to processing rules.
- Identify documents that require human review.
- View processed documents through a dashboard.
- Export processing reports in Excel and CSV formats.

## Technologies Used

- Python
- Pandas
- Streamlit
- PyPDF
- NumPy
- XlsxWriter

## Project Workflow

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

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

Make sure `requirements.txt` includes Streamlit and PyPDF:

```text
streamlit
pypdf
```

### 6. Run the application

```bash
streamlit run app.py
```

The dashboard will open in your browser, usually at:

```text
http://localhost:8501
```

## Sample Documents

The project includes sample documents for testing different document categories:

- Invoices
- Purchase Orders
- Contracts
- Support Requests
- General Documents

You can also upload your own text-based PDF and TXT documents.

Note: Scanned PDFs may require OCR before their text can be extracted.

## My Contributions

- Set up and executed the existing Python document-processing workflow.
- Extended the application with a Streamlit-based dashboard.
- Added support for uploading PDF and TXT documents through the interface.
- Integrated document processing results with dashboard views.
- Added options to download processed data and reports.

## Project Attribution

This project builds upon the original document-processing workflow by Lignum Automation.

Original repository:
https://github.com/Lignum-automation/ai-document-processing-workflow

The dashboard and upload enhancements are my additions.

---

**Author:** Ananya Rastogi
