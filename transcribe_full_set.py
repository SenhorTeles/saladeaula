import os
import subprocess
import speech_recognition as sr
from pydub import AudioSegment
from deep_translator import GoogleTranslator

downloads = os.path.expanduser('~\\Downloads')
mp3_path = os.path.join(downloads, 'Avicii, Alan Walker, Dua Lipa, Lost Frequencies & Kygo, The Chainsmokers Style - Summer Vibes #84 - Dan Nigro Deep.mp3')

print('Carregando áudio completo...')
audio = AudioSegment.from_file(mp3_path)
duration_sec = len(audio) / 1000
print(f'Duração total: {duration_sec / 60:.2f} minutos')

r = sr.Recognizer()
translator = GoogleTranslator(source='auto', target='pt')

chunk_duration_ms = 15000 # 15 segundos por bloco
transcripts = []

print('Iniciando varredura e transcrição de trechos com voz...')

# Vamos varrer o set (pulando de 15 em 15 segundos, ou podemos testar blocos)
# Para ser eficiente e não demorar horas, vamos verificar blocos e transcrever quando houver áudio relevante
for start_ms in range(0, len(audio), chunk_duration_ms):
    end_ms = min(start_ms + chunk_duration_ms, len(audio))
    chunk = audio[start_ms:end_ms]
    
    # Verificar se o chunk tem volume mínimo para valer a pena (evitar silêncio total)
    if chunk.dBFS < -35:
        continue
        
    chunk_path = os.path.join(downloads, 'temp_chunk.wav')
    chunk.export(chunk_path, format='wav')
    
    with sr.AudioFile(chunk_path) as source:
        try:
            audio_data = r.record(source)
            # Tentar reconhecer (geralmente inglês ou português)
            text = r.recognize_google(audio_data, language='en-US')
            if text and len(text.strip()) > 2:
                translated = translator.translate(text)
                min_sec = int(start_ms / 1000)
                m, s = divmod(min_sec, 60)
                time_str = f"{m:02d}:{s:02d}"
                entry = f"[{time_str}] Original: {text} | Tradução: {translated}"
                transcripts.append(entry)
                print(entry)
        except Exception:
            try:
                # Tentar em português caso seja pt
                with sr.AudioFile(chunk_path) as src2:
                    ad2 = r.record(src2)
                    text_pt = r.recognize_google(ad2, language='pt-BR')
                    if text_pt and len(text_pt.strip()) > 2:
                        min_sec = int(start_ms / 1000)
                        m, s = divmod(min_sec, 60)
                        time_str = f"{m:02d}:{s:02d}"
                        entry = f"[{time_str}] Português: {text_pt}"
                        transcripts.append(entry)
                        print(entry)
            except Exception:
                pass

if os.path.exists(os.path.join(downloads, 'temp_chunk.wav')):
    os.remove(os.path.join(downloads, 'temp_chunk.wav'))

output_txt = os.path.join(downloads, 'transcricao_traducao_completa.txt')
final_text = "\n".join(transcripts) if transcripts else "Nenhuma fala ou vocal claro detectado no set."

with open(output_txt, 'w', encoding='utf-8') as f:
    f.write(final_text)

print(f'\nProcesso concluído! Total de trechos com fala encontrados: {len(transcripts)}')
print(f'Salvo em: {output_txt}')
