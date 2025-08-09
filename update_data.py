
# Script de atualização automática do data.json
# Aqui você pode integrar com o feed que eu gerar semanalmente
import json
from datetime import datetime

# Exemplo de nova notícia
nova_noticia = {
    "Data": datetime.now().strftime("%Y-%m-%d"),
    "Empresa": "Empresa Exemplo",
    "Categoria": "Big Tech",
    "O_que_mudou": "Descrição da mudança.",
    "Insight": "Insight estratégico.",
    "%_Headcount": "5%",
    "Link": "https://exemplo.com/noticia"
}

with open("data.json", "r", encoding="utf-8") as f:
    data = json.load(f)

data["noticias"].insert(0, nova_noticia)

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
