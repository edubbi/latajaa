import streamlit as st
import yt_dlp
import os

def download_audio(url):
    # Käytetään laajennettuja headereita, jotka matkivat selainta
    ydl_opts = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
        },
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
            with st.spinner("Ladataan..."):
                filename = download_audio(url)
                if os.path.exists(filename):
                    with open(filename, "rb") as f:
                        st.download_button("Lataa tiedosto", f, file_name="kappale.mp3")
        except Exception as e:
            st.error(f"Virhe: {e}")
            st.write("---")
            st.write("Jos virhe on yhä 403, YouTube on estänyt kotiverkkosi IP-osoitteen.")
            st.write("Kokeile käyttää VPN-palvelua (esim. ProtonVPN) IP-osoitteen vaihtamiseksi.")
    else:
        st.warning("Syötä URL.")