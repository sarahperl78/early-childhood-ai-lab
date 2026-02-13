import streamlit as st

st.set_page_config(page_title="Parent Update Assistant", page_icon="🧠")

st.title("🧠 Parent Update Assistant Prototype")
st.caption(
    "Prototype designed to reduce educator cognitive load and increase consistency in parent communication."
)
st.write("This tool helps educators draft parent updates efficiently.")

tone = st.selectbox(
    "Tone",
    ["Warm & supportive", "Short & professional", "Highly encouraging"],
)

child_name = st.text_input("Child Name")
highlights = st.text_area("What went well today?")
challenges = st.text_area("Any challenges?")
support = st.text_area("Support given")

# Professional feature #2: optional sensitive note field
sensitive_note = st.text_input(
    "Sensitive note (optional)",
    placeholder="e.g., Keep neutral; no medical advice; suggest speaking together if needed.",
)

if st.button("Generate Template"):
    # Professional feature #1: require child name
    if not child_name.strip():
        st.error("Please enter the child's name.")
        st.stop()

    if tone == "Warm & supportive":
        intro = "Today was a meaningful and engaging day."
    elif tone == "Short & professional":
        intro = "Here is a summary of today."
    else:
        intro = "We’re so proud of the growth we’re seeing."

    message = f"""
Hi,

{intro}

Today {child_name} had a meaningful day. {highlights}

We also noticed {challenges}. To support {child_name}, we {support}.

Warmly,
[Your Name]
""".strip()

    # Professional feature #3: include sensitive note only if provided
    if sensitive_note.strip():
        message += f"\n\nNote: {sensitive_note.strip()}"

    st.text_area("Draft Message", value=message, height=250)
    st.success("Draft generated successfully.")
