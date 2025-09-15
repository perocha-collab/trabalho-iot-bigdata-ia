# Trabalho — Arquiteturas Disruptivas: IoT, Big Data e IA

Este repositório é um **template** para você editar no VS Code.

## Estrutura
trabalho-iot-bigdata-ia/
├─ src/
│  └─ python/
│     ├─ app.py
│     ├─ ingestor.py
│     └─ requirements.txt
├─ diagrams/
│  └─ architecture.mmd   (opcional)
├─ report/
│  ├─ Trabalho_ArquiteturasDisruptivas_RoggerRocha.docx
│  ├─ Trabalho_ArquiteturasDisruptivas_RoggerRocha.pdf
│  └─ prints/
│     ├─ health.png
│     └─ events.png
├─ start_projeto.bat
├─ stop_projeto.bat
└─ README.md


## Passo a passo (VS Code)

1. **Baixe e extraia** o `.zip` deste projeto.
2. Abra a pasta no **VS Code** (`File > Open Folder...`).
3. Instale extensões recomendadas:
   - *Markdown All in One*
   - *Mermaid Markdown Syntax Highlighting* (para visualizar o diagrama `.mmd`)
   - *Python* (Microsoft)
4. Crie um ambiente virtual (opcional, recomendado):
   - Windows:
     ```powershell
     python -m venv .venv
     .venv\Scripts\activate
     ```
   - Linux/macOS:
     ```bash
     pyt.hon3 -m venv .venv
     source .venv/bin/activate
     ```
5. Instale as dependências:
   ```bash
   pip install -r src/python/requirements.txt
   ```
6. Rode o protótipo de API:
   ```bash
   python src/python/app.py
   ```
7. Edite o relatório em `report/trabalho.md`. Gere PDF conforme sua preferência (por ex., *Markdown PDF* extension).
8. Edite o diagrama em `diagrams/architecture.mmd`.

## Dicas
- Use `Ctrl+K V` no VS Code para abrir a prévia do Markdown.
- Para publicar, exporte o `.md` para `.pdf` ou cole num `.docx`
