import streamlit as st
import yt_dlp
import os
from pydub import AudioSegment

def process_audio(filename):
    # Käytetään Pydubia äänen käsittelyyn
    audio = AudioSegment.from_file(filename)
    
    # Esimerkki: Normalisoidaan äänenvoimakkuus (tasaa äänet)
    normalized_audio = audio.normalize()
    
    # Tallennetaan muokattu versio
    output_filename = "valmis_" + filename
    normalized_audio.export(output_filename, format="mp3")
    return output_filename

def download_audio(url):
    ydl_opts = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'username': 'oauth2', 
        'password': '',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'raw_audio.mp3',
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        return 'raw_audio.mp3'

st.title("MP3 Lataaja + Pydub-muokkaus 🎵")
url = st.text_input("https://www.youtube.com/watch?v=DTHOg30pMlE")

if st.button("Lataa ja käsittele"):
    if url:
        try:
            with st.spinner("Ladataan ja muokataan ääntä..."):
                # 1. Lataus
                raw_file = download_audio(url)
                
                # 2. Pydub-käsittely
                final_file = process_audio(raw_file)
                
                # 3. Latausmahdollisuus
                with open(final_file, "rb") as f:
                    st.download_button("Lataa käsitelty MP3", f, file_name="kappale.mp3")
                    
                st.success("Valmis!")
        except Exception as e:
            st.error(f"Virhe: {e}")
            st.write("Muista katsoa terminaali, jos kyseessä on OAuth-kirjautuminen!")