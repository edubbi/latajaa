import streamlit as st
import yt_dlp
import os

def download_audio(url):
    # Lisätty user_agent, joka esiintyy tavallisena selaimena
    ydl_opts = {
        'format': 'bestaudio/best',
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36',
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
                
                # Luetaan tiedosto Streamlit-latauspainiketta varten
                if os.path.exists(filename):
                    with open(filename, "rb") as f:
                        st.download_button(
                            label="Lataa tiedosto tästä",
                            data=f,
                            file_name=filename,
                            mime="audio/mp3"
                        )
        except Exception as e:
            st.error(f"Virhe: {e}")
            st.write("Vinkki: Jos virhe jatkuu, varmista että yt-dlp on päivitetty (pip install -U yt-dlp) ja FFmpeg on asennettuna.")
    else:
        st.warning("Syötä kelvollinen URL.")