import streamlit as st
import fitz  # PyMuPDF for PDFs
from docx import Document as DocxDocument
from PIL import Image
import pytesseract
from io import BytesIO
import google.generativeai as genai
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
import re

# Configure Gemini
genai.configure(api_key="AIzaSyAc2kWKGPUGzXS2bG9X7nnKijvPZaguH6E")
model = genai.GenerativeModel("gemini-1.5-flash")

def extract_text(file):
    file.seek(0)
    fname = file.name.lower()
    if fname.endswith(".pdf"):
        try:
            text = ""
            with fitz.open(stream=file.read(), filetype="pdf") as doc:
                for page in doc:
                    text += page.get_text()
            return text
        except Exception as e:
            return f"Error reading PDF: {e}"
    elif fname.endswith(".docx"):
        try:
            file.seek(0)
            doc = DocxDocument(file)
            return "\n".join([para.text for para in doc.paragraphs])
        except Exception as e:
            return f"Error reading DOCX: {e}"
    elif fname.endswith((".jpg", ".jpeg", ".png")):
        try:
            file.seek(0)
            image = Image.open(file)
            text = pytesseract.image_to_string(image)
            return text
        except Exception as e:
            return f"Error reading image: {e}"
    else:
        return "Unsupported file type."

def parse_samples(samples_text):
    samples_dict = {}
    lines = [line.rstrip() for line in samples_text.splitlines()]
    qnum = None
    buffer = []
    collecting = False
    for line in lines:
        q_match = re.match(r"QUESTION\s*(\d+)\s*:", line, re.IGNORECASE)
        if q_match:
            if qnum is not None and buffer:
                samples_dict[qnum] = "\n".join(buffer).strip()
            qnum = int(q_match.group(1))
            buffer = []
            collecting = False
        elif line.strip().upper() == "SAMPLE ANSWER:":
            collecting = True
        elif collecting and qnum is not None:
            buffer.append(line)
    if qnum is not None and buffer:
        samples_dict[qnum] = "\n".join(buffer).strip()
    return samples_dict

def parse_student_answers(student_text):
    answers_dict = {}
    lines = [line.rstrip() for line in student_text.splitlines()]
    qnum = None
    buffer = []
    collecting = False
    for line in lines:
        q_match = re.match(r"QUESTION\s*(\d+)\s*:", line, re.IGNORECASE)
        if q_match:
            if qnum is not None and buffer:
                answers_dict[qnum] = "\n".join(buffer).strip()
            qnum = int(q_match.group(1))
            buffer = []
            collecting = False
        elif line.strip().upper() == "STUDENT ANSWER:":
            collecting = True
        elif collecting and qnum is not None:
            buffer.append(line)
    if qnum is not None and buffer:
        answers_dict[qnum] = "\n".join(buffer).strip()
    return answers_dict

def extract_marks_from_question(question):
    match = re.search(r"\((\d+)\s*MARKS?\)", question, re.IGNORECASE)
    if match:
        return int(match.group(1))
    return 10  # Default if not found

def generate_evaluation(question, sample_answer, student_answer, max_marks):
    prompt = f"""
You are an expert examiner.

Compare the following student answer to the sample answer for the given question.

Rules:
- If the student answer fully matches the content of the sample answer and is perfect, give full marks ({max_marks}).
- If the student answer matches the content of the sample answer, give 50% of allotted marks ({max_marks}).
- If the student answer contains the sample answer plus extra relevant content, give more than 50%(up to {max_marks}).
- If the student answer does not match the sample answer, give less than 50%.
- Justify the marks and provide feedback.

Return the response in this format:

Marks: <marks>
Justification: <justification>
Feedback: <feedback>

Question:
{question}

Sample Answer:
{sample_answer}

Student Answer:
{student_answer}
"""
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error from Gemini API: {e}"

def create_pdf(output_text):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=letter)
    textobject = c.beginText(40, 750)
    for line in output_text.split("\n"):
        textobject.textLine(line)
        if textobject.getY() < 40:
            c.drawText(textobject)
            c.showPage()
            textobject = c.beginText(40, 750)
    c.drawText(textobject)
    c.save()
    buffer.seek(0)
    return buffer

def create_docx(output_text):
    doc = DocxDocument()
    for line in output_text.split("\n"):
        doc.add_paragraph(line)
    buffer = BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer

# Streamlit UI

st.title("📊 AI Exam Evaluator (Sample Answer Based)")

st.markdown(
    """
Upload your files:
1️⃣ **Question Paper** (each question on a new line)  
2️⃣ **Sample Answers** (format: QUESTION 1: SAMPLE ANSWER: ... )  
3️⃣ **Student Answers** (format: QUESTION 1: STUDENT ANSWER: ... )
"""
)

q_file = st.file_uploader("Upload Question Paper (PDF/DOCX/JPG/PNG/TXT)", type=["pdf", "docx", "jpg", "jpeg", "png", "txt"])
s_file = st.file_uploader("Upload Sample Answers File (PDF/DOCX/JPG/PNG/TXT)", type=["pdf", "docx", "jpg", "jpeg", "png", "txt"])
a_file = st.file_uploader("Upload Student Answer Paper (PDF/DOCX/JPG/PNG/TXT)", type=["pdf", "docx", "jpg", "jpeg", "png", "txt"])

if st.button("Evaluate") and q_file and s_file and a_file:
    with st.spinner("Extracting questions and sample answers..."):
        question_text = extract_text(q_file)
        samples_text = extract_text(s_file)

    questions = [q.strip() for q in question_text.split("\n") if q.strip()]
    samples_dict = parse_samples(samples_text)

    st.header(f"Results for: {a_file.name}")
    answers_text = extract_text(a_file)
    student_answers_dict = parse_student_answers(answers_text)

    output_lines = [f"Evaluation Report - {a_file.name}", ""]
    total_marks = 0
    total_possible_marks = 0

    for i, question in enumerate(questions):
        qnum = i + 1
        student_answer = student_answers_dict.get(qnum, "No answer provided.")
        sample_answer = samples_dict.get(qnum, "No sample answer found for this question.")
        max_marks = extract_marks_from_question(question)

        with st.spinner(f"Evaluating Question {qnum}..."):
            evaluation = generate_evaluation(question, sample_answer, student_answer, max_marks)

        st.markdown(f"**Question {qnum}:** {question}")
        st.markdown(f"**Sample Answer:** {sample_answer}")
        st.markdown("**Evaluation Result:**")
        st.text(evaluation)

        try:
            marks_line = evaluation.splitlines()[0]
            marks_match = re.search(r"Marks\s*:\s*([0-9]+(\.[0-9]+)?)", marks_line)
            if marks_match:
                marks_float = float(marks_match.group(1))
                marks = int(round(marks_float))
            else:
                marks = 0
        except:
            marks = 0

        total_marks += marks
        total_possible_marks += max_marks

        output_lines.append(f"Question {qnum}: {question}")
        output_lines.append(f"Sample Answer: {sample_answer}")
        output_lines.append("Evaluation:")
        output_lines.append(evaluation)
        output_lines.append(f"Marks Scored: {marks} / {max_marks}")
        output_lines.append("")

    output_lines.append(f"Overall Marks: {total_marks} / {total_possible_marks}")

    combined_output = "\n".join(output_lines)
    pdf_buffer = create_pdf(combined_output)
    docx_buffer = create_docx(combined_output)

    st.success(f"✅ **Overall Marks: {total_marks} / {total_possible_marks}**")
    st.download_button(
        "📥 Download Evaluation as PDF",
        data=pdf_buffer,
        file_name=f"{a_file.name}_evaluation.pdf",
        mime="application/pdf"
    )
    st.download_button(
        "📥 Download Evaluation as DOCX",
        data=docx_buffer,
        file_name=f"{a_file.name}_evaluation.docx",
        mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    )
