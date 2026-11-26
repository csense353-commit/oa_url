import streamlit as st

st.markdown(
    """
    <style>
        /* Hide default Streamlit header, deploy button, and footer */
        [data-testid="stHeader"],
        [data-testid="stToolbar"],
        header,
        footer {
            display: none !important;
            visibility: hidden !important;
        }

        /* Water bottling theme: crisp glacial/spring gradient + subtle light ripples */
        .stApp {
            background:
                radial-gradient(circle at 12% 18%, rgba(255, 255, 255, 0.72) 0%, rgba(255, 255, 255, 0) 42%),
                radial-gradient(circle at 88% 8%, rgba(125, 211, 252, 0.35) 0%, rgba(125, 211, 252, 0) 45%),
                linear-gradient(180deg, #f0f9ff 0%, #e0f2fe 48%, #bae6fd 100%);
            color: #0c4a6e;
        }

        /* Keep main container spacing clean after hiding the top bar */
        .block-container {
            padding-top: 2rem !important;
            padding-bottom: 2rem !important;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

st.set_page_config(
    page_title="OneAqua URL",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded",  # "auto", "expanded", or "collapsed"
)

st.title("Welcome to OneAqua!")
col1,col2=st.columns(2)
with col1:
    st.subheader("Brochure")
    st.image("main_brochure.png")
    with open("main_brochure.png", "rb") as file:
        st.download_button(
            label="Download image",
            data=file,
            file_name="main_brochure.png",
            mime="image/png",
            width="stretch"
        )    

with col2:
    st.subheader("Digital Card")
    st.image("Card.png")
    cc1,cc2=st.columns(2)
    with cc2:
        with open("Card.png", "rb") as file:
            st.download_button(
                label="Download image",
                data=file,
                file_name="Card.png",
                mime="image/png"
            )    
    with cc1:
        vcf_content = (
            "BEGIN:VCARD\r\n"
            "VERSION:3.0\r\n"
            f"N:Hussain;Rayan;;;\r\n"
            f"FN:Rayan\r\n"
            f"ORG:OneAqua Enterprises\r\n"
            f"TEL;TYPE=CELL:7022419214\r\n"
            f"EMAIL;TYPE=PREF,INTERNET:8971170224\r\n"
            "END:VCARD\r\n"
        )
        st.download_button(
            label="Download Contact",
            data=vcf_content.encode("utf-8"),
            file_name=f"{'oneaqua_contact'}.vcf",
            mime="text/vcard",
            width="stretch",
            type="primary"
        )
        