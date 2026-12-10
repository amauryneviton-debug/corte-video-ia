# Ferramentas de edição

Scripts usados na amostra do Dia 1. Rodam na sessão (ffmpeg, Playwright/Chromium e Python já instalados). Ajustar os caminhos dos arquivos de entrada no topo de cada script.

- `gen.py`: define os trechos falados (início, fim e texto) e gera `states.json` com o tempo de cada palavra, estimado pelas pausas do áudio.
- `render.js`: renderiza em PNG transparente cada estado de legenda (palavra atual em amarelo), as cartelas e o degradê inferior. Rodar com `NODE_PATH=$(npm root -g) node render.js`.
- `comp.py`: compõe o vídeo 1080x1920 com ffmpeg: imagem com zoom lento e punch-ins, legendas, cartelas deslizando, efeitos sonoros e mixagem da voz.

Limites: os tempos das legendas são estimados (sem transcrição forçada) e o fundo é imagem estática. Com vídeo animado, trocar a imagem de entrada pelo clipe e manter o resto.
