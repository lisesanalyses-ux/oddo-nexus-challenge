ODDO Nexus // AbleToCompete Dev Challenge

ODDO Nexus je operativní dashboard nové generace pro správu úkolů a monitoring spolehlivosti systému (Reliability Management). Projekt demonstruje sílu AI-first vývoje – vytvoření robustního full-stack řešení s důrazem na stabilitu a čistý "Cyber-SOP" design.

🎯 Vize projektu
"Systém ODDO Nexus bol vyvinutý s prioritou na maximálnu prevádzkovú stabilitu (Reliability). Implementuje real-time monitoring incidentov, ktoré je možné jedným kliknutím transformovať na operatívne úlohy, čím sa eliminuje komunikačný šum medzi technickým monitoringom a manažmentom."

🚀 Klíčové vlastnosti
Real-time Incident Monitoring: Okamžitá vizualizace anomálií přímo z API.

One-Click Tasking: Inteligentní převod incidentů na řešitelné úkoly.

Striktní validace: Backend postavený na Pydantic schématech brání nekonzistenci dat.

Cyber-SOP UI: Rozhraní navržené pro maximální přehlednost v krizových situacích.

🛠️ Technický Stack
Backend: FastAPI (Python 3.10+)

Frontend: Vanilla JS, Tailwind CSS (Zero-dependency)

Validace: Pydantic (Striktní typová kontrola)

💻 Rychlý start (Demo scénář)
1. Spuštění systému
V adresáři projektu nainstalujte závislosti a spusťte server:

Bash
pip install fastapi uvicorn pydantic
python -m uvicorn main:app --reload
Následně otevřete v prohlížeči soubor ODOO Nexus.html.

2. Testovací příkazy (Demo pro porotu)
Pro simulaci reálného provozu vložte tyto příkazy do terminálu (při spuštěném serveru). Dashboard se okamžitě aktualizuje.

Pro Příkazový řádek (CMD):

DOS
:: Simulace kritického incidentu
curl -X POST http://127.0.0.1:8000/api/incidents -H "Content-Type: application/json" -d "{\"title\": \"Database Connection Timeout: Cluster 04\", \"severity\": \"Critical\"}"

:: Simulace bezpečnostní hrozby
curl -X POST http://127.0.0.1:8000/api/incidents -H "Content-Type: application/json" -d "{\"title\": \"High Traffic Anomaly: Source IP RU/CN\", \"severity\": \"Warning\"}"
Pro PowerShell:

PowerShell
# Simulace rozvojového úkolu
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/tasks -Method Post -ContentType "application/json" -Body '{"title": "AES-256 Encryption Layer", "description": "Implementace šifrování pro přenos dat."}'
📁 Struktura odevzdání
main.py – Backend API s validační logikou.

ODOO Nexus.html – Hlavní klientský dashboard.

README.md – Tato dokumentace.

Technický manuál.txt – Detailní popis endpointů a SOP.

Vytvořeno jako MVP pro AbleToCompete Dev Challenge 2026.