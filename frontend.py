import streamlit as st
import json

from extractor import extract_resume_info

st.title("Resume Information Extractor")

resume_text = st.text_area(
    "Paste Resume Text",
    height=250
)

if st.button("Extract Information"):

    if resume_text.strip() == "":
        st.warning("Please enter resume text")
    else:

        result = extract_resume_info(
            resume_text
        )

        try:
            data = json.loads(result)

            st.success(
                "Information Extracted Successfully"
            )

            st.json(data)

        except Exception as e:

            st.error(
                f"JSON Parse Error: {e}"
            )

            st.write("Raw Response:")
            st.code(result)