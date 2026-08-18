import os
import base64

import streamlit as st
from dotenv import load_dotenv
from groq import Groq


# =========================================================
# SETUP
# =========================================================

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

st.set_page_config(
    page_title="Doctor Handwriting Reader",
    page_icon="🩺",
    layout="wide"
)

if not GROQ_API_KEY:
    st.error("GROQ_API_KEY not found in .env")
    st.stop()

client = Groq(
    api_key=GROQ_API_KEY
)

MODEL_NAME = "qwen/qwen3.6-27b"


# =========================================================
# IMAGE TO BASE64
# =========================================================

def image_to_base64(uploaded_file):
    """
    Convert uploaded image to Base64.
    """

    image_bytes = uploaded_file.getvalue()

    encoded_image = base64.b64encode(
        image_bytes
    ).decode("utf-8")

    return encoded_image


# =========================================================
# OCR PROMPT
# =========================================================

OCR_PROMPT = """
You are an expert medical handwriting transcription system.

Your task is to TRANSCRIBE the uploaded doctor's prescription.

THIS IS NOT A SUMMARIZATION TASK.

Your goal is to read and reproduce as much of the ACTUAL
VISIBLE TEXT as possible.

=========================================================
MOST IMPORTANT RULE
=========================================================

READ THE ENTIRE PAGE.

Do NOT stop after finding the first medicine.

Do NOT summarize the prescription.

Do NOT select only the easiest or most important information.

Read EVERY visible:

- medicine
- medicine number
- brand name
- generic name
- strength
- dosage
- quantity
- frequency
- duration
- instruction
- symptom
- diagnosis if visibly written
- date
- patient information
- doctor information
- number
- abbreviation
- handwritten note

=========================================================
PRESERVE THE ORIGINAL ORDER
=========================================================

Read the page naturally:

TOP → MIDDLE → BOTTOM

and when applicable:

LEFT → RIGHT

VERY IMPORTANT:

If the prescription contains numbered medicines such as:

1. Medicine A
2. Medicine B
3. Medicine C
4. Medicine D
5. Medicine E

you MUST return ALL medicines in the SAME ORDER.

Do NOT rearrange them.

Do NOT combine medicines.

Do NOT remove medicines.

Do NOT create your own medicine list.

=========================================================
PRESERVE WHAT IS WRITTEN
=========================================================

Try to reproduce the visible text as closely as possible.

For example, if the prescription visibly contains:

Ventin 16 : 1 — OD x 10 day

then preserve the information in that form.

If it contains:

Sompraz D 40 : 1 — OD x 10 day

preserve it.

If it contains:

Ondem 4 : 1 — SOS

preserve it.

If it contains:

Neoril S : 1 — qn x 10 day

preserve it.

If it contains:

Jupiros E2 : 1 — bed time x 10 day

preserve it.

Do NOT convert the prescription into a medical explanation.

=========================================================
DIFFICULT HANDWRITING
=========================================================

Try your best to read difficult handwriting from the actual
visible strokes and characters.

If a word is reasonably readable but uncertain:

Ventin 16 (?)

If only part of a word is readable:

Ventin [UNCLEAR]

If the word genuinely cannot be read:

[UNCLEAR]

IMPORTANT:

Do not remove a medicine just because its handwriting is
difficult.

If you can partially read it, preserve the readable part
and mark the uncertain part as [UNCLEAR].

=========================================================
DO NOT GUESS MEDICALLY
=========================================================

NEVER invent:

- medicine names
- dosage
- strength
- quantity
- frequency
- duration
- patient information
- dates
- laboratory values
- diagnoses
- instructions

Do NOT replace unclear handwriting with a medicine that
would be medically likely.

Read what is visually written.

=========================================================
NUMBERS
=========================================================

Pay extra attention to numbers.

Carefully distinguish:

0 / O
1 / I / l
2 / Z
5 / S
6 / G
8 / B

Preserve numbers exactly as visible.

Preserve units such as:

mg
mcg
g
mL
L
%

=========================================================
PRESCRIPTION DETAILS
=========================================================

Pay special attention to:

- Rx
- medicine names
- brand names
- strength
- dosage
- quantity
- frequency
- duration
- morning/evening instructions
- laboratory values
- blood pressure
- symptoms
- dates
- doctor instructions
- abbreviations
- handwritten notes

=========================================================
FINAL CHECK
=========================================================

Before returning the answer:

1. Re-check the ENTIRE image.
2. Look at the top.
3. Look at the middle.
4. Look at the bottom.
5. Look at both left and right sides.
6. Count all visible medicines.
7. Check every medicine again.
8. Check every number.
9. Check every instruction.
10. Check that no visible line was skipped.
11. Keep medicines in their original order.

=========================================================
OUTPUT
=========================================================

Return ONLY the transcription.

Do NOT provide:

- explanations
- summaries
- diagnosis
- treatment recommendations
- medical advice
- medicine recommendations
- confidence explanation

This is OCR/transcription only.
"""


# =========================================================
# GROQ VISION OCR
# =========================================================

def transcribe_image(uploaded_file):

    encoded_image = image_to_base64(
        uploaded_file
    )

    mime_type = uploaded_file.type

    image_data_url = (
        f"data:{mime_type};base64,{encoded_image}"
    )

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "text",
                        "text": OCR_PROMPT
                    },
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": image_data_url
                        }
                    }
                ]
            }
        ],
        temperature=0.1,
        max_completion_tokens=3000,
        reasoning_effort="none"
    )

    return response.choices[0].message.content.strip()


# =========================================================
# CSS
# =========================================================

st.markdown(
    """
    <style>

    #MainMenu {
        visibility: hidden;
    }

    footer {
        visibility: hidden;
    }

    header {
        visibility: hidden;
    }

    .stApp {
        background-color: #f5f7fb;
    }

    .block-container {
        max-width: 1400px;
        padding-top: 1.2rem;
        padding-bottom: 1rem;
    }

    [data-testid="stFileUploader"] {
        background-color: #f8f9ff;
        border: 2px dashed #818cf8;
        border-radius: 12px;
        padding: 5px;
    }

    [data-testid="stImage"] img {
        max-height: 400px;
        object-fit: contain;
        border-radius: 10px;
    }

    .stButton > button {
        width: 100%;
        height: 44px;
        border-radius: 10px;
        font-weight: 600;
    }

    .stDownloadButton > button {
        width: 100%;
        border-radius: 9px;
    }

    div[data-testid="stVerticalBlock"] {
        gap: 0.45rem;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# =========================================================
# HEADER
# =========================================================

st.title("🩺 Doctor Handwriting Reader")

st.caption(
    "AI-powered handwriting transcription for medical documents"
)

st.divider()


# =========================================================
# TWO COLUMNS
# =========================================================

left, right = st.columns(
    [1, 1],
    gap="large"
)


# =========================================================
# LEFT SIDE
# =========================================================

with left:

    with st.container(border=True):

        st.subheader("📄 Upload Document")

        st.caption(
            "Upload a handwritten prescription or doctor's note."
        )

        uploaded_file = st.file_uploader(
            "📤 Choose a document",
            type=[
                "jpg",
                "jpeg",
                "png",
                "webp"
            ],
            help="For best accuracy, use a clear and well-lit image."
        )

        if uploaded_file:

            st.markdown(
                "**🖼️ Uploaded Document**"
            )

            st.image(
                uploaded_file,
                use_container_width=True
            )

            st.caption(
                f"{uploaded_file.name} • "
                f"{uploaded_file.size / 1024:.1f} KB"
            )

            analyze = st.button(
                "✨ Analyze Handwriting",
                type="primary"
            )

        else:

            st.info(
                "Upload a document above to begin."
            )

            analyze = False


# =========================================================
# RIGHT SIDE
# =========================================================

with right:

    with st.container(border=True):

        st.subheader("🤖 AI Transcription")

        st.caption(
            "AI will read the complete document and preserve "
            "the order of the visible text."
        )

        if not uploaded_file:

            st.info(
                "AI result will appear here after you upload "
                "a document."
            )

        elif not analyze:

            st.info(
                "Document ready. Click "
                "**Analyze Handwriting**."
            )

        else:

            try:

                with st.spinner(
                    "🤖 AI is reading the complete handwriting..."
                ):

                    result = transcribe_image(
                        uploaded_file
                    )

                st.success(
                    "Handwriting successfully transcribed."
                )

                st.markdown(
                    "### Extracted Text"
                )

                st.text_area(
                    "AI Result",
                    value=result,
                    height=500,
                    label_visibility="collapsed"
                )

                st.download_button(
                    "⬇️ Download Transcription",
                    data=result,
                    file_name="handwriting_transcription.txt",
                    mime="text/plain"
                )

            except Exception as e:

                st.error(
                    "❌ AI transcription failed. "
                    "Please try again."
                )

                with st.expander(
                    "Technical details"
                ):

                    st.code(
                        str(e)
                    )

        st.caption(
            "⚠️ OCR/transcription only. Always verify the "
            "result against the original document."
        )