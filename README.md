# 🚀 [Tips Hindawi](https://www.tipshindawi.com/) Challenge (June–July) 2026

> 🏆 This repository is my official submission for the [**Tips Hindawi**](https://www.tipshindawi.com/) **Challenge (June–July) 2026**.

## 👤 Participant

| Field            | Value                                |
| ---------------- | ------------------------------------ |
| Full Name        | Nouran Wagih                         |
| Project Name     | FixMate AI                           |
| GitHub Username  | nouranwagih                          |
| Challenge Batch  | June–July 2026                       |
| Training Program | Large Language Models (LLMs) Program |
| Organization     | [**Edrak for AI**](https://edrak4ai.com/en) |

---

# 📖 Project Overview

**FixMate AI** is an Arabic AI-powered troubleshooting assistant for **Samsung and LG washing machines**.

The user describes the washing machine problem in natural Arabic, optionally including the brand, error code, and symptoms. The system analyses the input, checks for dangerous signs, retrieves the most relevant troubleshooting record from a structured knowledge base, and returns a clear response containing:

- The meaning of the error code or problem
- Possible causes
- Safe troubleshooting steps
- Conditions that require stopping and contacting a technician

The project uses a **Retrieval-Augmented Generation (RAG)** pipeline to keep answers grounded in the provided knowledge base and reduce hallucinations.

The workflow is:

```text
User Question
    ↓
Pydantic Input Parser
    ↓
Safety Detection
    ↓
Clarification Check
    ↓
FAISS Retrieval
    ↓
Qwen Response Formatting
    ↓
Pydantic Output Parser
    ↓
Structured Final Response
```

---

# ✨ Features

- Arabic natural-language troubleshooting for washing machines
- Supports **Samsung** and **LG**
- Recognises washing machine error codes
- Retrieves grounded answers using **FAISS**
- Uses a separate safety knowledge base for dangerous situations
- Detects signs such as smoke, sparks, burning smells, hot plugs, and water near electricity
- Stops normal troubleshooting when a critical safety risk is detected
- Requests additional information when the user description is not sufficient
- Uses Pydantic for structured input and output validation
- Provides possible causes, safe steps, stop conditions, and technician recommendations
- Includes a Flask API endpoint
- Includes a Streamlit user interface
- Can be demonstrated from Kaggle using Cloudflare Tunnel

---

# 🛠️ Technologies Used

| Technology | Purpose |
| ---------- | ------- |
| Python | Main programming language |
| PyTorch | Model inference |
| Hugging Face Transformers | Loading and running the language model |
| Qwen2.5-1.5B-Instruct | Arabic response generation and input analysis |
| Sentence Transformers | Text embeddings |
| multilingual-e5-small | Multilingual embedding model |
| FAISS | Vector similarity search |
| LangChain | Document handling, vector store integration, and output parsers |
| Pydantic | Structured input and output validation |
| Flask | Local REST API |
| Streamlit | Web user interface |
| Cloudflare Tunnel | Temporary public demo URL |
| Kaggle GPU | Model execution environment |
| JSON | FixMate knowledge base |

---

# ⚙️ Installation

## 1. Clone the repository

```bash
git clone https://github.com/nouranwagih/fixmate-ai.git
cd fixmate-ai
```

## 2. Install the required packages

```bash
pip install -r requirements.txt
```

## 3. Required project files

Make sure the following files are available:

```text
fixmate-ai/
│
├── assets/
│   ├── normal-input.png
│   ├── normal-result.png
│   ├── normal-details.png
│   ├── safety-input.png
│   └── safety-result.png
│
├── FixMate_RAG.ipynb
├── app.py
├── fixmate_knowledge_base.json
├── requirements.txt
├── README.md
└── FixMate_Error_Codes_Table.pdf
```

## 4. Run the notebook

Open `FixMate_RAG.ipynb` on Kaggle or Jupyter and run the cells in order.

For Kaggle, enable a GPU accelerator before loading the language model.

---

# 🚀 Usage

## Notebook usage

Run:

```python
result = run_fixmate(
    "غسالة سامسونج ظهر فيها كود 4C ومش بتسحب مية"
)
```

The returned dictionary contains:

```text
success
parsed_issue
structured_output
displayed_answer
sources
```

## API usage

The Flask API exposes:

```text
POST /diagnose
```

Example request:

```python
import requests

response = requests.post(
    "http://127.0.0.1:8000/diagnose",
    json={
        "question": "غسالة LG مش بتصرف المية وظهر كود OE"
    }
)

print(response.json())
```

## Streamlit interface

After starting the API, run:

```bash
streamlit run app.py --server.port 8501
```

Then open:

```text
http://127.0.0.1:8501
```

When running inside Kaggle, a Cloudflare Quick Tunnel can be used to generate a temporary public URL.

## Example questions

```text
غسالة سامسونج ظهر فيها كود 4C ومش بتسحب مية

غسالة LG مش بتصرف المية وظهر كود OE

غسالة LG ظهر فيها كود UE وبتتهز جامد

غسالة سامسونج بتطلع دخان وفي ريحة شياط من الفيشة

الغسالة بتعمل صوت عالي جدًا أثناء العصر
```

---

# 📸 Demo

## ✅ Normal Diagnosis

The following example shows a normal Samsung washing-machine diagnosis for error code `4C`.

<p align="center">
  <img src="assets/normal-input.png" alt="FixMate normal diagnosis input" width="48%">
  <img src="assets/normal-result.png" alt="FixMate normal diagnosis result" width="48%">
</p>

<p align="center">
  <img src="assets/normal-details.png" alt="FixMate normal diagnosis details" width="75%">
</p>

## ⚠️ Safety Alert

The following example shows FixMate detecting sparks and a hot electrical wire. The normal troubleshooting flow is stopped, and critical safety instructions are displayed instead.

<p align="center">
  <img src="assets/safety-input.png" alt="FixMate safety alert input" width="48%">
  <img src="assets/safety-result.png" alt="FixMate safety alert result" width="48%">
</p>

The safety workflow gives priority to immediate protective actions and prevents unsafe home troubleshooting.

---

# 📈 Results

The final FixMate AI pipeline successfully:

- Built a vector database from **25 washing machine faults**
- Built a separate safety vector store from **12 safety rules**
- Supported **Samsung and LG**
- Retrieved the correct source for tested error codes
- Returned `SAM-001` for Samsung `4C`
- Returned `LG-002` for LG `OE`
- Returned `LG-004` for LG `UE`
- Returned `SAFE-001` for smoke and burning-smell situations
- Prevented unsupported diagnosis when the question lacked enough information
- Produced validated structured responses using Pydantic
- Exposed the model through a working Flask API
- Provided an Arabic Streamlit interface

Example normal result:

```text
Question:
غسالة سامسونج ظهر فيها كود 4C ومش بتسحب مية

Response Type:
fault

Source:
SAM-001
```

Example safety result:

```text
Question:
غسالة سامسونج بتطلع دخان وفي ريحة شياط من الفيشة

Response Type:
safety

Risk Level:
critical

Source:
SAFE-001
```

---

# 🔮 Future Improvements

- Add more washing machine brands and models
- Request and use the exact appliance model number
- Expand the knowledge base with additional verified error codes
- Add image input for control-panel error screens
- Add voice input and Arabic speech output
- Store user troubleshooting history
- Add technician booking or service-centre recommendations
- Deploy the application using a permanent hosting service
- Add automated retrieval and safety evaluation tests

---

# 📚 About the Challenge

This project was developed as part of the [**Tips Hindawi**](https://www.tipshindawi.com/) **Challenge (June–July) 2026**.

[Tips Hindawi](https://www.tipshindawi.com/) is the internships department of [**Edrak for AI**](https://edrak4ai.com/en), and the challenge encourages participants to build real-world projects, apply practical skills, and showcase their work through GitHub.

For more information about the challenge, training programs, and upcoming batches, visit the official [Tips Hindawi](https://www.tipshindawi.com/) website.

---

# 📄 License

This project is shared for educational and portfolio purposes.

The troubleshooting content is intended for initial guidance only. Critical electrical, smoke, fire, and water-related situations should always be handled according to the included safety rules and by a qualified technician when required.
