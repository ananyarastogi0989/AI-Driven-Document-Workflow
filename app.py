
import sys
from pathlib import Path
from io import BytesIO
from datetime import datetime

import streamlit as st
import pandas as pd
from pypdf import PdfReader

# --------------------------------------------------
# PROJECT PATHS AND IMPORTS
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent
SRC_DIR = BASE_DIR / "src"

sys.path.insert(0, str(SRC_DIR))

from classify import classify_documents
from summarize import enrich_documents
from route import route_documents
from review import apply_review_rules


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="AI Document Processing Workflow",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    .main-title {
        font-size: 30px;
        font-weight: 700;
        color: #153b32;
    }

    .subtitle {
        color: #64748b;
        font-size: 15px;
    }

    div[data-testid="stMetric"] {
        background-color: white;
        padding: 18px;
        border-radius: 12px;
        border: 1px solid #e5e7eb;
    }

    .stButton button {
        background-color: #145c45;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 20px;
    }

    .stButton button:hover {
        background-color: #0f4534;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DOCUMENT TEXT EXTRACTION
# --------------------------------------------------

def extract_uploaded_text(uploaded_file):

    file_name = uploaded_file.name
    extension = Path(file_name).suffix.lower()

    if extension == ".txt":

        text = uploaded_file.getvalue().decode(
            "utf-8",
            errors="replace"
        ).strip()

    elif extension == ".pdf":

        pdf = PdfReader(
            BytesIO(uploaded_file.getvalue())
        )

        if pdf.is_encrypted:
            raise ValueError(
                "Password-protected PDFs are not supported."
            )

        pages = []

        for page in pdf.pages:
            pages.append(page.extract_text() or "")

        text = "\n".join(pages).strip()

        if not text:
            raise ValueError(
                "No selectable text found. "
                "This may be a scanned PDF requiring OCR."
            )

    else:
        raise ValueError("Unsupported file format.")

    if not text:
        raise ValueError("The document is empty.")

    return {
        "Document_Name": file_name,
        "File_Type": extension,
        "Character_Count": len(text),
        "Raw_Text": text,
    }


# --------------------------------------------------
# PROCESS DOCUMENTS USING EXISTING MODULES
# --------------------------------------------------

def process_documents(uploaded_files):

    records = []
    errors = []

    for file in uploaded_files:

        try:
            record = extract_uploaded_text(file)
            records.append(record)

        except Exception as error:
            errors.append(
                f"{file.name}: {error}"
            )

    if not records:
        raise ValueError(
            "No documents could be extracted."
        )

    documents_df = pd.DataFrame(records)

    # Existing project pipeline

    classified_df = classify_documents(
        documents_df
    )

    enriched_df = enrich_documents(
        classified_df
    )

    routed_df = route_documents(
        enriched_df
    )

    processed_df = apply_review_rules(
        routed_df
    )

    processed_df["Processed_At"] = (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    )

    return processed_df, errors


# --------------------------------------------------
# EXCEL REPORT GENERATION
# --------------------------------------------------

def generate_excel_report(df):

    output = BytesIO()

    review_df = df[
        df["Review_Required"] == "Yes"
    ].copy()

    routing_summary = (
        df.groupby("Route_To", dropna=False)
        .size()
        .reset_index(name="Document_Count")
    )

    type_summary = (
        df.groupby("Document_Type", dropna=False)
        .size()
        .reset_index(name="Document_Count")
    )

    export_df = df.drop(
        columns=["Raw_Text"],
        errors="ignore"
    )

    review_export = review_df.drop(
        columns=["Raw_Text"],
        errors="ignore"
    )

    summary = pd.DataFrame({
        "Metric": [
            "Total Documents",
            "Auto-Processed",
            "Human Review",
            "High Confidence",
        ],
        "Value": [
            len(df),
            (df["Review_Required"] == "No").sum(),
            (df["Review_Required"] == "Yes").sum(),
            (df["Classification_Confidence"] == "High").sum(),
        ],
    })

    with pd.ExcelWriter(
        output,
        engine="xlsxwriter"
    ) as writer:

        summary.to_excel(
            writer,
            sheet_name="Executive Summary",
            index=False
        )

        export_df.to_excel(
            writer,
            sheet_name="Processed Documents",
            index=False
        )

        review_export.to_excel(
            writer,
            sheet_name="Human Review Queue",
            index=False
        )

        routing_summary.to_excel(
            writer,
            sheet_name="Routing Summary",
            index=False
        )

        type_summary.to_excel(
            writer,
            sheet_name="Classification Summary",
            index=False
        )

        workbook = writer.book

        header_format = workbook.add_format({
            "bold": True,
            "font_color": "white",
            "bg_color": "#145c45",
            "text_wrap": True,
        })

        for sheet_name, worksheet in writer.sheets.items():

            worksheet.freeze_panes(1, 0)
            worksheet.hide_gridlines(2)

            worksheet.set_row(
                0, 25, header_format
            )

            worksheet.set_column(
                0, 30, 22
            )

    output.seek(0)

    return output.getvalue()


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.markdown("## 📄 DocumentFlow")

    st.caption("Intelligent Document Management")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Upload Documents",
            "Processed Documents",
            "Human Review Queue",
            "Reports",
        ],
    )

    st.divider()

    st.markdown("### Processing Engine")

    st.success("Python workflow connected")

    st.caption("TXT and PDF document support")


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown(
    '<div class="main-title">'
    'AI Document Processing Workflow'
    '</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Automated classification, information extraction, '
    'business routing and human review.'
    '</div>',
    unsafe_allow_html=True
)

st.write("")


# --------------------------------------------------
# SESSION STATE
# --------------------------------------------------

if "processed_df" not in st.session_state:
    st.session_state.processed_df = None

if "processing_errors" not in st.session_state:
    st.session_state.processing_errors = []


# --------------------------------------------------
# DASHBOARD
# --------------------------------------------------

if page == "Dashboard":

    st.subheader("Overview")

    df = st.session_state.processed_df

    if df is None:

        st.info(
            "No documents processed in this session yet. "
            "Open Upload Documents to get started."
        )

        st.markdown("### Workflow")

        st.markdown("""
        1. Upload PDF or TXT documents.
        2. Extract document text.
        3. Classify document types.
        4. Extract important business information.
        5. Route documents to the correct department.
        6. Flag documents requiring human review.
        """)

    else:

        total = len(df)

        auto = (
            df["Review_Required"] == "No"
        ).sum()

        review = (
            df["Review_Required"] == "Yes"
        ).sum()

        high = (
            df["Classification_Confidence"] == "High"
        ).sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Documents",
            total
        )

        col2.metric(
            "Auto-Processed",
            int(auto)
        )

        col3.metric(
            "Human Review",
            int(review)
        )

        col4.metric(
            "High Confidence",
            int(high)
        )

        st.divider()

        left, right = st.columns(2)

        with left:

            st.markdown("### Document Classification")

            type_counts = df[
                "Document_Type"
            ].value_counts()

            st.bar_chart(type_counts)

        with right:

            st.markdown("### Department Routing")

            route_counts = df[
                "Route_To"
            ].value_counts()

            st.bar_chart(route_counts)

        st.markdown("### Recent Documents")

        display_columns = [
            "Document_Name",
            "Document_Type",
            "Classification_Confidence",
            "Route_To",
            "Review_Required",
        ]

        st.dataframe(
            df[display_columns],
            use_container_width=True,
            hide_index=True
        )


# --------------------------------------------------
# UPLOAD DOCUMENTS
# --------------------------------------------------

elif page == "Upload Documents":

    st.subheader("Upload Business Documents")

    st.write(
        "Upload one or multiple documents "
        "to process them automatically."
    )

    uploaded_files = st.file_uploader(
        "Choose PDF or TXT files",
        type=["pdf", "txt"],
        accept_multiple_files=True,
    )

    if uploaded_files:

        st.success(
            f"{len(uploaded_files)} file(s) selected."
        )

        for file in uploaded_files:

            st.write(
                f"📄 {file.name} "
                f"({file.size / 1024:.1f} KB)"
            )

        if st.button(
            "Process Documents",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Processing documents..."
                ):

                    processed_df, errors = (
                        process_documents(uploaded_files)
                    )

                    st.session_state.processed_df = (
                        processed_df
                    )

                    st.session_state.processing_errors = (
                        errors
                    )

                st.success(
                    f"Successfully processed "
                    f"{len(processed_df)} document(s)!"
                )

                st.balloons()

            except Exception as error:

                st.error(
                    f"Processing failed: {error}"
                )

    if st.session_state.processing_errors:

        st.warning("Some files could not be processed.")

        for error in st.session_state.processing_errors:
            st.write(f"- {error}")


# --------------------------------------------------
# PROCESSED DOCUMENTS
# --------------------------------------------------

elif page == "Processed Documents":

    st.subheader("Processed Documents")

    df = st.session_state.processed_df

    if df is None:

        st.info("Upload and process documents first.")

    else:

        search = st.text_input(
            "Search document name"
        )

        filtered = df.copy()

        if search:

            filtered = filtered[
                filtered["Document_Name"]
                .str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        st.dataframe(
            filtered.drop(
                columns=["Raw_Text"],
                errors="ignore"
            ),
            use_container_width=True,
            hide_index=True
        )

        st.markdown("### Document Details")

        selected = st.selectbox(
            "Select a document",
            df["Document_Name"].tolist()
        )

        document = df[
            df["Document_Name"] == selected
        ].iloc[0]

        st.write(
            "**Document Type:**",
            document["Document_Type"]
        )

        st.write(
            "**Classification Confidence:**",
            document["Classification_Confidence"]
        )

        st.write(
            "**Primary Entity:**",
            document["Primary_Entity"]
        )

        st.write(
            "**Reference Number:**",
            document["Reference_Number"]
        )

        st.write(
            "**Summary:**",
            document["Summary"]
        )

        st.write(
            "**Department:**",
            document["Route_To"]
        )

        with st.expander("View original document text"):

            st.text(document["Raw_Text"])


# --------------------------------------------------
# HUMAN REVIEW QUEUE
# --------------------------------------------------

elif page == "Human Review Queue":

    st.subheader("Human Review Queue")

    df = st.session_state.processed_df

    if df is None:

        st.info("No documents available.")

    else:

        review_df = df[
            df["Review_Required"] == "Yes"
        ].copy()

        st.metric(
            "Documents requiring review",
            len(review_df)
        )

        if review_df.empty:

            st.success(
                "No documents require human review."
            )

        else:

            columns = [
                "Document_Name",
                "Document_Type",
                "Route_To",
                "Review_Reason",
                "Amount",
            ]

            st.dataframe(
                review_df[columns],
                use_container_width=True,
                hide_index=True
            )

            for _, row in review_df.iterrows():

                with st.expander(
                    row["Document_Name"]
                ):

                    st.write(
                        "**Reason:**",
                        row["Review_Reason"]
                    )

                    st.write(
                        "**Recommended Department:**",
                        row["Route_To"]
                    )

                    st.write(
                        "**Summary:**",
                        row["Summary"]
                    )

                    st.caption(
                        "This dashboard flags documents "
                        "for human review; it does not "
                        "approve or reject them."
                    )


# --------------------------------------------------
# REPORTS
# --------------------------------------------------

elif page == "Reports":

    st.subheader("Download Reports")

    df = st.session_state.processed_df

    if df is None:

        st.info(
            "Process documents before generating reports."
        )

    else:

        excel_data = generate_excel_report(df)

        csv_data = (
            df.drop(
                columns=["Raw_Text"],
                errors="ignore"
            )
            .to_csv(index=False)
            .encode("utf-8")
        )

        review_data = (
            df[
                df["Review_Required"] == "Yes"
            ]
            .drop(
                columns=["Raw_Text"],
                errors="ignore"
            )
            .to_csv(index=False)
            .encode("utf-8")
        )

        st.markdown("### Available Reports")

        col1, col2 = st.columns(2)

        with col1:

            st.download_button(
                "📊 Download Excel Report",
                data=excel_data,
                file_name="Document_Processing_Report.xlsx",
                mime=(
                    "application/vnd.openxmlformats-officedocument."
                    "spreadsheetml.sheet"
                ),
                use_container_width=True,
            )

        with col2:

            st.download_button(
                "📄 Download Processed CSV",
                data=csv_data,
                file_name="Processed_Documents.csv",
                mime="text/csv",
                use_container_width=True,
            )

        st.download_button(
            "📋 Download Human Review Queue",
            data=review_data,
            file_name="Human_Review_Queue.csv",
            mime="text/csv",
        )

        st.success(
            "Your reports are ready for download."
        )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "AI Document Processing Workflow | "
    "Python • Pandas • Streamlit • Rule-Based Processing"
)
