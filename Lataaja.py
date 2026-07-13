import os
import ssl
import re
from pytubefix import YouTube

# Korjataan tietokoneen SSL-yhteysvirheet
ssl._create_default_https_context = ssl._create_unverified_context

# 1. Haetaan video YouTubesta
url = "https://www.youtube.com/watch?v=kUYoefkaw30&list=RDTK4tP21mang&index=4"
yt = YouTube(url)

# Siivotaan videon nimi tiedostojärjestelmälle sopivaksi (poistetaan kielletyt merkit)
# Tämä estää "path"-virheet, jos videon nimessä on erikoismerkkejä
safe_title = re.sub(r'[\\/*?:"<>|]', "", yt.title)

print(f"Yhteys muodostettu videoon: {yt.title}")

# 2. Suodatetaan paras äänivirta
audio_stream = yt.streams.filter(only_audio=True).first()

# 3. Ladataan tiedosto videon nimellä
# Emme enää poista mitään, vaan annamme tiedoston tallentua omalla nimellään
target_filename = f"{safe_title}.m4a"
print(f"Ladataan tiedostoa: {target_filename}...")
audio_stream.download(filename=target_filename)

# 4. Muutetaan pääte .mp3-muotoon
if os.path.exists(target_filename):
    final_filename = f"{safe_title}.mp3"
    # Jos samanniminen mp3 on jo olemassa, tämä ei ylikirjoita automaattisesti,
    # mutta voit lisätä tänne tarkistuksen, jos haluat estää sen.
    os.rename(target_filename, final_filename)
    
    print("\n" + "="*50)
    print(f"VALMIS! Biisi tallennettu nimellä: {final_filename}")
    print("="*50)
else:
    print("Virhe: Lataus epäonnistui.")