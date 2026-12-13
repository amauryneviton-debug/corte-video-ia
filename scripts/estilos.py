"""Estilos de manchete/CTA/lembretes. Cada pasta guarda o estilo usado em <pasta>/estilo.txt (para manchete, CTA e botão Seguir combinarem).
resolve(pasta, ESTILO): cj1a|cj1b|cj2a|cj2c força; 'cj1'/'cj2' reveza entre os dois do conjunto (estado em trabalho/.ultimo_estilo_cjN);
vazio = cj1a (clássico). Se a pasta já tem estilo.txt, reaproveita (a menos que NOVO_ESTILO=1)."""
import os
VERM = (200, 16, 30, 255); VERDE = (0, 150, 110, 255); AMAR = (255, 214, 0, 255); PRETO = (10, 10, 10, 255)
PAL = {
    'cj1a': dict(tag='VIRALIZOU', acc=VERM, tagtxt='white', painel=(255, 255, 255, 255), txt=(15, 15, 15, 255), ult=VERM, sub=(90, 90, 90, 255),
                 pilula=(20, 20, 20, 255), cta='reto', ctafundo=(200, 16, 30, 235), ctatxt='white', ctarod=(255, 230, 230), card=(22, 22, 24, 255)),
    'cj1b': dict(tag='VIRALIZOU', acc=VERM, tagtxt='white', painel=(10, 10, 10, 250), barra=True, txt='white', ult=(255, 70, 80, 255), sub=(200, 200, 200, 255),
                 pilula=(10, 10, 10, 255), cta='barra', ctafundo=(10, 10, 10, 245), ctatxt='white', ctarod=(255, 150, 155), card=(14, 14, 16, 255)),
    'cj2a': dict(tag='SAÚDE', acc=VERDE, tagtxt='white', painel=(255, 255, 255, 255), txt=(15, 15, 15, 255), ult=VERDE, sub=(90, 90, 90, 255),
                 pilula=(6, 78, 60, 255), cta='reto', ctafundo=(0, 120, 90, 238), ctatxt='white', ctarod=(215, 245, 235), card=(8, 62, 50, 255)),
    'cj2c': dict(tag='', acc=AMAR, tagtxt=PRETO, painel=None, txt='white', ult=PRETO, sub='white',
                 pilula=(12, 12, 12, 255), cta='barra', ctafundo=(10, 10, 10, 235), ctatxt='white', ctarod=(255, 224, 80), card=(14, 14, 14, 255)),
}
ORDEM = {'cj1': ['cj1a', 'cj1b'], 'cj2': ['cj2a', 'cj2c']}

def resolve(pasta, pedido=''):
    arq = os.path.join(pasta, 'estilo.txt')
    if os.path.exists(arq) and not os.environ.get('NOVO_ESTILO') and not (pedido in PAL):
        e = open(arq).read().strip()
        if e in PAL: return e
    if pedido in PAL: e = pedido
    elif pedido in ORDEM:
        est = os.path.join(os.path.dirname(os.path.abspath(pasta)), '.ultimo_estilo_' + pedido)
        ult = open(est).read().strip() if os.path.exists(est) else ''
        o = ORDEM[pedido]; e = o[(o.index(ult) + 1) % len(o)] if ult in o else o[0]
        open(est, 'w').write(e)
    else: e = 'cj1a'
    open(arq, 'w').write(e)
    return e
