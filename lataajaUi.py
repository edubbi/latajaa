import streamlit as st
import yt_dlp
import os

def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': '%(title)s.%(ext)s',
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        return f"{info['title']}.mp3"

st.title("MP3 Lataaja 🎵")
st.write("Liitä YouTube-linkki alle ladataksesi äänen MP3-muodossa.")

url = st.text_input("YouTube URL:")

if st.button("Lataa MP3"):
    if url:
        try:
            with st.spinner("Ladataan ja muunnetaan tiedostoa..."):
                filename = download_audio(url)
                st.success(f"Valmis! {filename} on ladattu.")
                
                # Tarjotaan tiedosto ladattavaksi
                with open(filename, "rb") as f:
                    st.download_button(
                        label="Lataa tiedosto tästä",
                        data=f,
                        file_name=filename,
                        mime="audio/mp3"
                    )
        except Exception as e:
            st.error(f"Virhe: {e}")
    else:
        st.warning("Syötä kelvollinen URL.")