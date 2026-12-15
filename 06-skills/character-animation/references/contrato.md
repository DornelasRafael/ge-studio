# Contrato universal de animação (Remotion e HyperFrames usam o mesmo)

```json
{
  "character": "robo-expressivo",
  "position": [0, 0, 0], "rotation": [0, 0, 0], "scale": 0.37,
  "sequencia": [
    { "animation": "idle", "start": 0, "duration": 1.5, "loop": true },
    { "animation": "wave", "start": 1.5, "duration": 2, "speed": 1, "transition": 0.4 },
    { "animation": "walk", "start": 3.5, "duration": 2, "loop": true, "transition": 0.3,
      "position": [-0.8, 0, 0], "to": [0.8, 0, 0], "face_direction": true },
    { "animation": "pausa", "start": 5.5, "duration": 0.5 },
    { "animation": "thumbs_up", "start": 6, "duration": 1.5, "transition": 0.3, "rotation": [0, 0, 0] }
  ],
  "camadas": [{ "animation": "wave", "start": 4, "duration": 1.5, "ossos": ["RightArm", "RightForeArm", "RightHand"], "peso": 1 }],
  "articulacoes": [{ "osso": "Head", "rot": [0, 25, 0], "start": 6.2, "duration": 1.3, "transition": 0.2 }],
  "expressoes": [{ "nome": "surprise", "start": 1.6, "duration": 1.2, "transition": 0.2 }],
  "fala": { "palavras": [{ "ini": 1.0, "fim": 1.4 }], "morph": "jawOpen" },
  "piscar": true
}
```
- Modo Narration-Driven Gestures (`references/gestos-narracao.md`): `"animation": "repouso"` (bloco sem clipe, usa `pose_repouso`), `articulacoes[].osc` (Hz, vai e volta) e `"vida": {respirar, cabeca, olhar:[{start,duration,yaw,pitch}], semente}`. O contrato é gerado por `scripts/gestos_narracao.py`.
- Tempos em **segundos** a partir do início do personagem (`inicio` no adaptador desloca na composição).
- Bloco: `animation` (id padronizado ou `"pausa"`), `start` (padrão: fim do anterior), `duration`, `speed`, `loop` (true | false | N), `transition`, `offset` (começar o clipe adiantado), `position`/`to`/`face_direction`, `rotation` (graus), `scale`.
- `animation` é o id do catálogo; o manifesto traduz para o clipe real. Um array simples de blocos também vale.
- A edição final, textos, efeitos e montagem continuam nas skills de vídeo; o contrato só descreve o personagem.
- Modelo pronto em `templates/` não precisa ser reescrito por cena: troque só o contrato.
