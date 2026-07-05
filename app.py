
import streamlit as st

st.title("AI-Based Fake Job Posting Detection System")

job = st.text_area("Enter Job Description")

if st.button("Predict"):
    job_tfidf = tfidf.transform([job])
    prediction = model.predict(job_tfidf)

    if prediction[0] == 1:
        st.error("⚠️ Fake Job Posting")
    else:
        st.success("✅ Real Job Posting")
