import streamlit as st
import yt_dlp
import os

def download_audio(url):
    # Käytetään virallista oauth-tunnistautumista
    ydl_opts = {
        'format': 'bestaudio/best',
        'youtube_include_dash_manifest': False,
        'noplaylist': True,
        'username': 'oauth2', # Pakottaa virallisen oauth-tavan
        'password': '',       # Jätetään tyhjäksi
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'song.mp3',
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        return 'song.mp3'

st.title("MP3 Lataaja 🎵")
url = st.text_input("YouTube URL:")

if st.button("Lataa MP3"):
    if url:
        try:
            with st.spinner("Ladataan... (Tarkista terminaali!)"):
                filename = download_audio(url)
                with open(filename, "rb") as f:
                    st.download_button("Lataa tiedosto", f, file_name="kappale.mp3")
        except Exception as e:
            st.error(f"Virhe: {e}")
            st.write("Tärkeää: Katso terminaaliisi (komentokehotteeseen)!")
            st.write("Jos näet tekstin 'Please visit ...', sinun on avattava kyseinen linkki selaimessa ja syötettävä siellä näkyvä koodi.")
    else:
        st.warning("Syötä URL.")