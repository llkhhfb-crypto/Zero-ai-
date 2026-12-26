
import streamlit as st
from google_auth_oauthlib.flow import Flow
from googleapiclient.discovery import build

st.set_page_config(page_title="ZERO AI", page_icon="🤖")

st.title("🤖 ZERO AI")
st.subheader("ZEROBOXx YouTube Assistant")

st.write("Connect your YouTube channel to get started.")

SCOPES = ["https://www.googleapis.com/auth/youtube.readonly"]

if "credentials" not in st.session_state:
    st.session_state.credentials = None

if st.button("Connect YouTube"):
    try:
        config = {
            "web": {
                "client_id": st.secrets["google"]["client_id"],
                "client_secret": st.secrets["google"]["client_secret"],
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [st.secrets["google"]["redirect_uri"]]
            }
        }

        flow = Flow.from_client_config(config, scopes=SCOPES)
        flow.redirect_uri = st.secrets["google"]["redirect_uri"]

        url, state = flow.authorization_url(
            access_type="offline",
            include_granted_scopes="true",
            prompt="consent"
        )

        st.session_state.oauth_state = state
        st.link_button("Continue with Google", url)

    except Exception as e:
        st.error("Google setup incomplete. Please configure app secrets.")

if st.query_params.get("code"):
    try:
        config = {
            "web": {
                "client_id": st.secrets["google"]["client_id"],
                "client_secret": st.secrets["google"]["client_secret"],
                "auth_uri": "https://accounts.google.com/o/oauth2/auth",
                "token_uri": "https://oauth2.googleapis.com/token",
                "redirect_uris": [st.secrets["google"]["redirect_uri"]]
            }
        }

        flow = Flow.from_client_config(config, scopes=SCOPES)
        flow.redirect_uri = st.secrets["google"]["redirect_uri"]
        flow.fetch_token(code=st.query_params["code"])

        credentials = flow.credentials
        youtube = build("youtube", "v3", credentials=credentials)

        result = youtube.channels().list(
            part="snippet",
            mine=True
        ).execute()

        if result.get("items"):
            st.success("YouTube channel connected!")
            st.write(result["items"][0]["snippet"]["title"])
        else:
            st.warning("No YouTube channel found.")

    except Exception:
        st.error("Connection failed. Please check Google settings.")

st.caption("ZERO AI will not publish videos without your permission.")
