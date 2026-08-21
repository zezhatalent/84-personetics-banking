import json, os
from dotenv import load_dotenv
load_dotenv()
with open("personetics_config.json", encoding="utf-8") as f:
    CFG=json.load(f)
MOCK={"status":"offline demo","product":"Personetics Engage","message": """Insights: spending, budgets, goals -> proactive nudges personalized per customer."""  }

def run_demo():
    print(json.dumps(MOCK, indent=2))
    print(f"Config: {CFG.get('platform','Personetics')}")

if __name__=="__main__":
    run_demo()
