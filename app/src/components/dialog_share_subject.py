import streamlit as st

import segno
import io


import os

@st.dialog("Share Class Link")
def share_subject_dialog(subject_name, subject_code):
    # Fetch from env, default to local dev server so QR codes work locally
    app_domain = os.environ.get("APP_DOMAIN", "localhost:8501")
    # Make sure we don't duplicate http:// if it's already there, but for simplicity let's format it properly
    prefix = "http://" if "localhost" in app_domain else "https://"
    join_url = f"{prefix}{app_domain}/?join-code={subject_code}"

    st.header("Scan to Join")

    qr = segno.make(join_url)

    out = io.BytesIO()

    qr.save(out, kind='png', scale=10, border=1)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('### Copy Link')
        st.code(join_url, language="text")
        st.code(subject_code, language="text")
        st.info('Copy this link to share on Whatsapp or Email')

    with col2:
        st.markdown('### Scan to Join')
        st.image(out.getvalue(), caption='QRCODE for class joining')

        

