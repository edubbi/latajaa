import streamlit as st
import yt_dlp
import os

def download_audio(url):
    # Käytetään OAuth2-tunnistautumista.
    # Tämä ohittaa 403-virheen, koska se käyttää virallista kirjautumista.
    ydl_opts = {
        'format': 'bestaudio/best',
        'username': 'oauth2', 
        'password': '',
        'noplaylist': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        'outtmpl': 'song.%(ext)s',
    }
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        return 'song.mp3'

st.title("MP3 Lataaja 🎵")
url = st.text_input("YouTube URL:")

if st.button("Lataa MP3"):
    if url:
        try:
            with st.spinner("Ladataan... TÄRKEÄÄ: Katso terminaaliisi!"):
                filename = download_audio(url)
                if os.path.exists(filename):
                    with open(filename, "rb") as f:
                        st.download_button("Lataa tiedosto tästä", f, file_name="kappale.mp3")
        except Exception as e:
            st.error(f"Virhe: {e}")
            st.write("---")
            st.write("### OHJE VIRHEESEEN:")
            st.write("1. Katso terminaali-ikkunaasi (musta ikkuna, jossa koodi pyörii).")
            st.write("2. Jos terminaalissa lukee 'Please visit https://www.google.com/device...', kopioi linkki selaimeen.")
            st.write("3. Syötä siellä näkyvä koodi ja vahvista kirjautuminen.")
            st.write("4. Kun olet tehnyt tämän, paina 'Lataa MP3' uudelleen.")
    else:
        st.warning("Syötä kelvollinen URL.")