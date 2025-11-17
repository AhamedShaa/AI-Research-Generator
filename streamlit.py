import streamlit as st
import requests
import json
from fpdf import FPDF

st.title("AI Research Generator")

API_URL = "https://5i3ndai6ge.execute-api.us-east-1.amazonaws.com/dev/research"

topic = st.text_input("Enter a research topic:", "AI in Healthcare")

if st.button("Generate Research Report"):
    with st.spinner("Generating..."):
        payload = json.dumps({"topic": topic})
        headers = {"Content-Type": "application/json"}

        response = requests.post(API_URL, headers=headers, data=payload)

        if response.status_code == 200:
            try:
                data = response.json()
                body = json.loads(data.get("body", "{}"))

                st.success(body.get("message", ""))

                st.subheader("📄 Research Report")
                report_text = body.get("response", "")
                st.write(report_text)

                st.info(f"S3 Bucket: {body.get('s3_bucket')}")
                st.info(f"S3 Key: {body.get('s3_key')}")

                # PDF Download Button
                if report_text:
                    pdf = FPDF()
                    pdf.add_page()
                    pdf.set_font("Arial", "B", 16)
                    pdf.cell(0, 10, f"Research Report: {topic}", ln=True, align="C")
                    pdf.ln(10)
                    pdf.set_font("Arial", size=12)
                    pdf.multi_cell(0, 10, report_text)
                    
                    pdf_output = pdf.output(dest='S').encode('latin-1')
                    
                    st.download_button(
                        label="📥 Download as PDF",
                        data=pdf_output,
                        file_name=f"research_report_{topic.replace(' ', '_')}.pdf",
                        mime="application/pdf"
                    )

            except Exception as e:
                st.error(f"Error parsing response: {e}")
                st.write(response.text)
        else:
            st.error(f"Request failed with status: {response.status_code}")
            st.write(response.text)
