import streamlit as st

from assistant.handbook import parse_sections
from assistant.qa import answer, load_handbook


def main():
    st.set_page_config(page_title="HR Policy Assistant", layout="centered")
    st.title("HR Policy Assistant")
    st.caption("Tarangini Softworks · Employee handbook")

    with st.form("policy_question"):
        question = st.text_input(
            "Ask a handbook question",
            placeholder="What is the hotel limit per night for grade G2 in India?",
        )
        submitted = st.form_submit_button("Ask", type="primary")

    if not submitted:
        return

    question = question.strip()
    if not question:
        st.warning("Enter a question about the employee handbook.")
        return

    try:
        result = answer(question)
    except FileNotFoundError:
        st.error("Generate your handbook with data/generate.py, then try again.")
        return

    citation = result["section"]
    if citation is None:
        st.info(result["answer"])
        return

    st.subheader("Answer")
    st.write(result["answer"])
    st.caption(f"Source · {citation}")

    for section in parse_sections(load_handbook()):
        if section.citation == citation:
            with st.expander("Read the handbook section"):
                st.markdown(section.text)
            break


if __name__ == "__main__":
    main()