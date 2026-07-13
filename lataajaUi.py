import streamlit as st
import yt_dlp
import os

def download_audio(url):
    # Käytetään selaimesi omaa evästetietokantaa suoraan Windowsin polusta
    # Vaihda 'chrome' -> 'edge', jos käytät Edgeä
    ydl_opts = {
        'format': 'bestaudio/best',
        'cookiesfrombrowser': ('chrome',), 
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'downloaded_audio.mp3',
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        return 'downloaded_audio.mp3'

st.title("MP3 Lataaja 🎵")
url = st.text_input("YouTube URL:")

if st.button("Lataa MP3"):
    if url:
        try:
            with st.spinner("Ladataan..."):
                filename = download_audio(url)
                with open(filename, "rb") as f:
                    st.download_button("Lataa tiedosto tästä", f, file_name="kappale.mp3")
        except Exception as e:
            st.error(f"Virhe: {e}")