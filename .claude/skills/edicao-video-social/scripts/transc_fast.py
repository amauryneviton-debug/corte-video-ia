import json, sys, subprocess
import numpy as np
from faster_whisper import WhisperModel
wav, out, model = sys.argv[1], sys.argv[2], sys.argv[3]
ranges = [tuple(map(float, r.split("-"))) for r in sys.argv[4:]]
m = WhisperModel(model, device="cpu", compute_type="int8", cpu_threads=4)
PROMPT = ("Aplicação de toxina botulínica, o Botox, em paciente masculino. Termos: full face, glabela, testa, "
          "pés de galinha, vincos, prócero, corrugador, frontal, músculo, olhar cansado, simetria, sagital, blefaroplastia.")
res = []
for lo, hi in ranges:
    raw = subprocess.run(["ffmpeg","-v","error","-ss",str(lo),"-t",str(hi-lo),"-i",wav,"-f","f32le","-ac","1","-ar","16000","-"],
                         capture_output=True, check=True).stdout
    audio = np.frombuffer(raw, dtype=np.float32)
    segs, _ = m.transcribe(audio, language="pt", word_timestamps=True, vad_filter=True,
                           condition_on_previous_text=False, initial_prompt=PROMPT, beam_size=1)
    for s in segs:
        d = {"start": s.start+lo, "end": s.end+lo, "text": s.text.strip(),
             "words": [{"w": w.word, "s": w.start+lo, "e": w.end+lo} for w in (s.words or [])]}
        res.append(d); print(f"{d['start']:7.1f} {d['text']}", flush=True)
json.dump(res, open(out, "w"), ensure_ascii=False)
print("FIM", flush=True)
