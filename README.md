# TAD Tracker

Estado e próximos passos do **Tesla Assisted Driving** (TAD, antes FSD Supervised) na UE, depois da aprovação por maioria qualificada no comité TCMV a 15 de dezembro de 2026.

Site: https://tad-tracker.web.app (PT | EN)

- Cronologia "O que vem a seguir": votação, decisão de execução da Comissão (janeiro de 2027, segundo a porta-voz), homologação UE pela RDW e lançamento da Tesla. Cada passo tem estado (concluído / seguinte / pendente). Edita o array `STEPS` em `tools/template.html`.
- Mapa de disponibilidade: 12 países com aprovação nacional vs 15 que chegam com a homologação europeia (array `C`, campo `appr`).
- Só factos com fonte; o que não está confirmado fica por indicar.
- Uma única página estática (`index.html`) alojada no Firebase Hosting (plano gratuito).
- Mapa: Natural Earth 1:50m Admin 0 (domínio público). `python3 tools/build.py` junta `tools/map.json` e `tools/template.html` e gera `index.html`.
