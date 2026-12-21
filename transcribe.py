import os
import subprocess
import speech_recognition as sr

downloads = os.path.expanduser('~\\Downloads')
mp3_path = os.path.join(downloads, 'Summer_Vibes_2min.mp3')
wav_path = os.path.join(downloads, 'Summer_Vibes_2min.wav')

print('Convertendo MP3 para WAV...')
subprocess.run(['ffmpeg', '-y', '-i', mp3_path, '-ac', '1', '-ar', '16000', wav_path], check=True)

r = sr.Recognizer()

# Como o arquivo tem 2 minutos, vamos dividir em pedaços de 30 segundos para a API do Google reconhecer perfeitamente
from pydub import AudioSegment
from pydub.silence import split_on_silence

audio = AudioSegment.from_wav(wav_path)
chunk_length_ms = 30000  # 30 segundos
chunks = [audio[i:i+chunk_length_ms] for i in range(0, len(audio), chunk_length_ms)]

full_transcript = []

print(f'Total de partes (chunks) para transcrever: {len(chunks)}')

for idx, chunk in enumerate(chunks):
    chunk_path = os.path.join(downloads, f'chunk_{idx}.wav')
    chunk.export(chunk_path, format='wav')
    
    print(f'Transcrevendo parte {idx+1}/{len(chunks)}...')
    with sr.AudioFile(chunk_path) as source:
        audio_data = r.record(source)
        try:
            text = r.recognize_google(audio_data, language='pt-BR') # ou en se for inglês
            # se não reconhecer em pt-BR, podemos tentar 'en-US'
            full_transcript.append(f"[Parte {idx+1}]: {text}")
        except sr.UnknownValueError:
            try:
                text = r.recognize_google(audio_data, language='en-US')
                full_transcript.append(f"[Parte {idx+1} (EN)]: {text}")
            except Exception as e:
                full_transcript.append(f"[Parte {idx+1}]: (Áudio instrumental ou incompreensível)")
        except Exception as e:
            full_transcript.append(f"[Parte {idx+1}]: (Erro na transcrição: {e})")
            
    if os.path.exists(chunk_path):
        os.remove(chunk_path)

print('\n--- TRANSCRIÇÃO COMPLETA ---')
result_text = '\n'.join(full_transcript)
print(result_text)

with open(os.path.join(downloads, 'transcricao.txt'), 'w', encoding='utf-8') as f:
    f.write(result_text)
