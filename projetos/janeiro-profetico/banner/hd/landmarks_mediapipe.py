# landmarks: olhos (centro), queixo, topo da testa; imprime JSON
import sys, json, numpy as np
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from PIL import Image
M='/tmp/claude-0/s/626983868610/scratchpad/models/face_landmarker.task'
det=vision.FaceLandmarker.create_from_options(vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=M),num_faces=1))
out={}
for p in sys.argv[1:]:
    im=Image.open(p).convert('RGBA'); a=np.array(im)
    al=a[...,3:]/255.; rgb=(a[...,:3]*al+128*(1-al)).astype(np.uint8)
    s=min(1,1600/max(rgb.shape[:2])); small=np.array(Image.fromarray(rgb).resize((int(rgb.shape[1]*s),int(rgb.shape[0]*s))))
    r=det.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=np.ascontiguousarray(small)))
    if not r.face_landmarks: out[p]=None; continue
    L=r.face_landmarks[0]; H,W=small.shape[:2]
    P=lambda i:(L[i].x*W/s,L[i].y*H/s)
    le=np.mean([P(i) for i in (33,133,159,145)],0); re=np.mean([P(i) for i in (362,263,386,374)],0)
    out[p]=dict(le=le.tolist(),re=re.tolist(),chin=P(152),top=P(10),nose=P(1))
print(json.dumps(out))
