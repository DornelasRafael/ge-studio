# Formatos confirmados no Premiere

## 02/12/2026 · Premiere Pro 2026 · XML FCP7 do xml_premiere.py (teste_premiere_v01) · OK (confirmado pela pessoa, com print)
- Cortes em V1 (3 clipes), vertical 1080x1920, 30 fps.
- Sobreposição ProRes 4444 em V2.
- Zoom por Basic Motion (escala fixa e com keyframes).
- Áudio estéreo numa trilha só (A1).
- 3 marcadores de sequência.

## Ainda NÃO testado
29,97 (NTSC), fades/transições de áudio, keyframes de posição (seguir o rosto), efeitos sonoros em trilhas extras, a volta do XML
exportado pelo Premiere. Fazer um teste curto no primeiro uso de cada um.

## 02/12/2026 · Premiere Pro 2026 · gravação de iPhone (teste_curto_premiere_v02) · OK (confirmado pela pessoa)
- HEVC 4K gravado deitado com marca de giro: o Premiere NÃO gira sozinho pelo XML; precisa de Basic Motion rotation 90 e escala 50.
- v01 (sem giro) entrou virado; áudio e tempo certos. Inclui clipe de 60 qps em sequência de 30.
