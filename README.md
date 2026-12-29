# Pràctica - Visualització de dades

En aquesta pràctica analitzem la relació entre el PIB per càpita i el percentatge de matriculacions de vehicles elèctrics a Europa entre els anys 2020 i 2025.

L'objectiu és veure si els països amb un PIB per càpita semblant tenen quotes de matriculació elèctrica molt diferents i com evolucionen aquestes diferències al llarg dels anys.

Enllaç a la visualització a GitHub Pages: https://oleksandrml.github.io/data-visualization-project/

## Execució

Creem un entorn virtual de Python:

```bash
python3 -m venv .venv
```

Activem l'entorn virtual:

```bash
source .venv/bin/activate
```

Instal·lem les dependències:

```bash
pip install -r requirements.txt
```

Processem i transformem les dades:

```bash
python3 process_raw_data.py
```

Creem la visualització:

```bash
python3 create_visualization.py
```