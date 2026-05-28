# 📊 AI Exam Evaluator (Sample Answer Based)

## 📌 Project Overview

AI Exam Evaluator is a Streamlit-based web application that automatically evaluates student answers using Google's Gemini AI model.

The system compares:

* Question Paper
* Sample Answers
* Student Answers

and generates:

* Marks
* Justification
* Feedback
* Downloadable PDF/DOCX evaluation reports

The application supports multiple file formats including:

* PDF
* DOCX
* JPG/JPEG
* PNG
* TXT

---

# 🚀 Features

✅ Upload Question Papers
✅ Upload Sample Answers
✅ Upload Student Answer Sheets
✅ AI-based Evaluation using Gemini API
✅ OCR Support for Images using Tesseract
✅ Automatic Marks Calculation
✅ Feedback & Justification Generation
✅ Export Results as PDF
✅ Export Results as DOCX
✅ Streamlit User Interface

---

# 🛠️ Technologies Used

* Python
* Streamlit
* Google Gemini AI
* PyMuPDF
* Python-Docx
* Pillow
* Pytesseract OCR
* ReportLab

---

# 📂 Project Structure

```bash
AI-Exam-Evaluator/
│
├── app.py
├── requirements.txt
├── README.md
└── sample_files/
```

---

# 📥 Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/yourusername/AI-Exam-Evaluator.git
cd AI-Exam-Evaluator
```

---

## 2️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 📦 Required Libraries

```txt
streamlit
PyMuPDF
python-docx
Pillow
pytesseract
google-generativeai
reportlab
```

---

# ⚙️ Configure Gemini API

Replace the API key in the code:

```python
genai.configure(api_key="YOUR_API_KEY")
```

Get your API key from:

[Google AI Studio](https://aistudio.google.com?utm_source=chatgpt.com)

---

# ▶️ Run the Application

```bash
streamlit run app.py
```

---

# 📄 Input File Format

## Question Paper Format

Each question should be written on a new line.

Example:

```txt
QUESTION 1: What is Artificial Intelligence? (10 MARKS)
QUESTION 2: Explain Machine Learning. (5 MARKS)
```

---

## Sample Answer Format

```txt
QUESTION 1:
SAMPLE ANSWER:
Artificial Intelligence is the simulation of human intelligence by machines.

QUESTION 2:
SAMPLE ANSWER:
Machine Learning is a subset of AI that enables systems to learn from data.
```

---

## Student Answer Format

```txt
QUESTION 1:
STUDENT ANSWER:
Artificial Intelligence allows machines to think and act like humans.

QUESTION 2:
STUDENT ANSWER:
Machine Learning helps systems improve automatically using experience.
```

---

# 📊 Evaluation Process

The system:

1. Extracts text from uploaded files
2. Parses questions and answers
3. Sends data to Gemini AI
4. Compares student answers with sample answers
5. Generates:

   * Marks
   * Justification
   * Feedback
6. Calculates total marks
7. Creates downloadable reports

---

# 📁 Output

The application generates:

* Evaluation Report
* Total Marks
* PDF Download
* DOCX Download

---

# 🧠 AI Evaluation Rules

* Full match → Full marks
* Partial match → Around 50% marks
* Extra relevant content → More than 50%
* Wrong answer → Less than 50%

---

# 📷 OCR Support

Images containing handwritten or printed text are processed using Tesseract OCR.

Supported image formats:

* JPG
* JPEG
* PNG

---

# 🔒 Security Note

⚠️ Never expose your Gemini API key publicly.

Instead of hardcoding:

```python
genai.configure(api_key="YOUR_API_KEY")
```

Use environment variables:

```python
import os
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
```

---

# 📌 Future Improvements

* Multi-student evaluation
* Handwriting recognition improvement
* Database integration
* Teacher dashboard
* Result analytics
* Accuracy enhancement
* Cloud deployment

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository
2. Create a new branch
3. Commit changes
4. Push to branch
5. Open a Pull Request

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

Developed using Python, Streamlit, and Gemini AI.
