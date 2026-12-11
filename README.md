# TAD Tracker

Mapa interativo para simular a votação do **Tesla Assisted Driving** (antes FSD Supervised) no comité TCMV da UE, a 15 de dezembro de 2026. Clica nos países para os marcar como "a favor" e vê em tempo real se os requisitos da maioria qualificada são atingidos: pelo menos 15 dos 27 Estados-Membros e 65% da população da UE.

Página: https://tad-tracker.web.app

- Alojamento: Firebase Hosting (plano Spark, sem faturação).
- Idiomas: PT/EN (botão no topo; `?lang=en` ou `?lang=pt`; a escolha fica guardada).
- Ao abrir, os 12 países que já aprovaram o TAD a nível nacional estão selecionados.
- População: Decisão (UE, Euratom) 2025/2427 do Conselho (valores para 2026).
- Mapa: Natural Earth 1:50m (domínio público).
- `tools/build.py` gera o `index.html` a partir de `tools/template.html` e `tools/map.json`.

Página não oficial. Dados revistos a 11 de dezembro de 2026.
