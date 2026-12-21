import os
import subprocess
import speech_recognition as sr
from deep_translator import GoogleTranslator

downloads = os.path.expanduser('~\\Downloads')
mp3_path = os.path.join(downloads, 'Summer_Vibes_2min.mp3')
wav_path = os.path.join(downloads, 'Summer_Vibes_2min_trans.wav')

print('Preparando áudio de 2 minutos para transcrição...')
subprocess.run(['ffmpeg', '-y', '-i', mp3_path, '-ac', '1', '-ar', '16000', wav_path], check=True)

r = sr.Recognizer()
translator = GoogleTranslator(source='auto', target='pt')

from pydub import AudioSegment
audio = AudioSegment.from_wav(wav_path)

chunk_ms = 10000 # blocos de 10 segundos
transcripts = []

print('Transcrevendo os 2 minutos...')
for i, start_ms in enumerate(range(0, len(audio), chunk_ms)):
    end_ms = min(start_ms + chunk_ms, len(audio))
    chunk = audio[start_ms:end_ms]
    
    if chunk.dBFS < -40:
        continue
        
    chunk_path = os.path.join(downloads, 'temp_c.wav')
    chunk.export(chunk_path, format='wav')
    
    with sr.AudioFile(chunk_path) as source:
        try:
            audio_data = r.record(source)
            text = r.recognize_google(audio_data, language='en-US')
            if text:
                translated = translator.translate(text)
                sec = int(start_ms / 1000)
                m, s = divmod(sec, 60)
                transcripts.append(f"[{m:02d}:{s:02d}] {text} -> {translated}")
        except:
            try:
                with sr.AudioFile(chunk_path) as src2:
                    ad2 = r.record(src2)
                    text_pt = r.recognize_google(ad2, language='pt-BR')
                    if text_pt:
                        sec = int(start_ms / 1000)
                        m, s = divmod(sec, 60)
                        transcripts.append(f"[{m:02d}:{s:02d}] {text_pt}")
            except:
                pass

if os.path.exists(chunk_path):
    os.remove(chunk_path)
if os.path.exists(wav_path):
    os.remove(wav_path)

print('\n--- RESULTADO DOS 2 MINUTOS ---')
if transcripts:
    for t in transcripts:
        print(t)
    with open(os.path.join(downloads, 'transcricao_2min.txt'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(transcripts))
else:
    print("Nenhum trecho com voz foi identificado nesses 2 minutos (só instrumental/batidas).")
