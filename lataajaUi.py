import streamlit as st
import yt_dlp
import os

def download_audio(url):
    # Käytetään laajennettuja headereita, jotka matkivat selaimen toimintaa
    ydl_opts = {
        'format': 'bestaudio/best',
        'noplaylist': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
        'http_headers': {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36',
            'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,*/*;q=0.8',
            'Accept-Language': 'en-US,en;q=0.5',
            'Sec-Fetch-Mode': 'navigate',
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
st.write("Huom: Jos saat yhä 403-virheen, YouTube on estänyt kotiverkkosi IP-osoitteen.")
url = st.text_input("YouTube URL:")

if st.button("Lataa MP3"):
    if url:
        try:
            with st.spinner("Ladataan ja muunnetaan..."):
                filename = download_audio(url)
                if os.path.exists(filename):
                    with open(filename, "rb") as f:
                        st.download_button(
                            label="Lataa tiedosto tästä",
                            data=f,
                            file_name="kappale.mp3",
                            mime="audio/mp3"
                        )
        except Exception as e:
            st.error(f"Virhe: {e}")
            st.write("---")
            st.write("Vinkki: Kokeile jakaa netti puhelimesta (Hotspot). Jos se toimii sillä, kotiverkkosi on estolistalla.")
    else:
        st.warning("Syötä kelvollinen URL.")