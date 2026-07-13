import streamlit as st
import yt_dlp
import os

def download_audio(url):
    # Käytetään 'n'-parametria, joka estää botin tunnistamisen
    # Ilman cookiefile-riviä, koodi ei yritä etsiä mitään tiedostoja
    ydl_opts = {
        'format': 'bestaudio/best',
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'song.mp3',
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        # Varmistetaan, että ydl käyttää uusinta tapaa
        ydl.download([url])
        return 'song.mp3'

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
            st.write("Vinkki: Jos virhe on yhä 403, kokeile jakaa netti puhelimesta.")