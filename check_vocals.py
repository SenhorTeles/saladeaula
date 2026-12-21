import os
import subprocess
import speech_recognition as sr
from pydub import AudioSegment

downloads = os.path.expanduser('~\\Downloads')
mp3_path = os.path.join(downloads, 'Avicii, Alan Walker, Dua Lipa, Lost Frequencies & Kygo, The Chainsmokers Style - Summer Vibes #84 - Dan Nigro Deep.mp3')

# Vamos verificar trechos de 30 segundos ao longo do set (ex: minuto 5, 10, 15, etc.) para ver onde tem vocal
audio = AudioSegment.from_file(mp3_path)
print('Duração total do set:', len(audio) / 1000, 'segundos')

r = sr.Recognizer()

# Testar alguns minutos diferentes onde costuma ter vocais em mixagens
timestamps = [60, 180, 300, 600, 900, 1200] # 1min, 3min, 5min, 10min, 15min, 20min

for t in timestamps:
    if t * 1000 >= len(audio):
        break
    chunk = audio[t*1000 : (t+30)*1000]
    chunk_path = os.path.join(downloads, f'sample_{t}.wav')
    chunk.export(chunk_path, format='wav')
    
    with sr.AudioFile(chunk_path) as source:
        audio_data = r.record(source)
        try:
            text = r.recognize_google(audio_data, language='pt-BR')
            print(f'Minuto {t//60}: {text}')
        except:
            try:
                text = r.recognize_google(audio_data, language='en-US')
                print(f'Minuto {t//60} (EN): {text}')
            except:
                print(f'Minuto {t//60}: [Sem voz / Instrumental]')
    if os.path.exists(chunk_path):
        os.remove(chunk_path)
