import argparse
import json
import time
from datetime import datetime
from pathlib import Path
import pandas as pd
from playwright.sync_api import sync_playwright

BASE_DIR = Path(__file__).resolve().parents[2]
CSV_PATH = BASE_DIR / "src" / "data" / "produtos.csv"
STATUS_PATH = BASE_DIR / "src" / "data" / "status.json"
SCREENSHOT_DIR = BASE_DIR / "src" / "assets" / "screenshots"

LOGIN_URL = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"

SELECTORS = {
  "email": "input[type='email']",
  "password": "input[type='password']",
  "login_button": "button[type='submit']",
  "code": "#codigo",
  "brand": "#marca",
  "type": "#tipo",
  "category": "#categoria",
  "unit_price": "#preco_unitario",
  "cost": "#custo",
  "notes": "#obs",
  "submit": "#pgtpy-botao",
  "success": "#codigo"
}

def now_str(): return datetime.now().strftime("%H:%M:%S")

def write_status(data):
  STATUS_PATH.parent.mkdir(parents=True, exist_ok=True)
  STATUS_PATH.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")

def new_status(total):
  return {
    "total": total,
    "cadastrados": 0,
    "falhas": 0,
    "atual": "-",
    "status": "rodando",
    "ultimo_erro": "-",
    "inicio": now_str(),
    "ultima_atualizacao": now_str(),
    "falhas_lista": []
  }

def fill(page, selector, value): page.locator(selector).first.fill(str(value))

def do_login(page, email, password):
  page.goto(LOGIN_URL)
  page.wait_for_selector(SELECTORS["email"], timeout=15000)
  fill(page, SELECTORS["email"], email)
  fill(page, SELECTORS["password"], password)
  page.locator(SELECTORS["login_button"]).first.click()
  page.wait_for_timeout(3000)

def register_products(page, table, status):
  for row in table.index:
    code = str(table.loc[row, "codigo"])
    status["atual"] = f"Produto {row + 1} / {status['total']} - codigo {code}"
    status["ultima_atualizacao"] = now_str()
    write_status(status)
    try:
      page.wait_for_selector(SELECTORS["code"], timeout=10000)
      fill(page, SELECTORS["code"], code)
      fill(page, SELECTORS["brand"], str(table.loc[row, "marca"]))
      fill(page, SELECTORS["type"], str(table.loc[row, "tipo"]))
      fill(page, SELECTORS["category"], str(table.loc[row, "categoria"]))
      fill(page, SELECTORS["unit_price"], str(table.loc[row, "preco_unitario"]))
      fill(page, SELECTORS["cost"], str(table.loc[row, "custo"]))
      notes = table.loc[row, "obs"]
      if not pd.isna(notes): fill(page, SELECTORS["notes"], str(notes))
      page.locator(SELECTORS["submit"]).first.click()
      page.wait_for_timeout(1000)
      status["cadastrados"] += 1
    except Exception as error:
      status["falhas"] += 1
      status["ultimo_erro"] = f"codigo {code} - {error}"
      status["falhas_lista"].append({"codigo": code, "erro": str(error)})
      SCREENSHOT_DIR.mkdir(parents=True, exist_ok=True)
      page.screenshot(path=str(SCREENSHOT_DIR / f"erro-{code}.png"))
    status["ultima_atualizacao"] = now_str()
    write_status(status)

def main():
  parser = argparse.ArgumentParser()
  parser.add_argument("--headed", action="store_true", help="Mostra o navegador trabalhando")
  args = parser.parse_args()
  user_email = input("Digite seu e-mail: ")
  user_password = input("Digite sua senha: ")
  print(f"Lendo CSV em: {CSV_PATH}")
  products_table = pd.read_csv(CSV_PATH)
  print(products_table)
  status = new_status(len(products_table))
  write_status(status)
  with sync_playwright() as playwright:
    browser = playwright.chromium.launch(headless=not args.headed)
    page = browser.new_page()
    try:
      do_login(page, user_email, user_password)
      register_products(page, products_table, status)
    finally:
      status["status"] = "finalizado"
      status["atual"] = "-"
      status["ultima_atualizacao"] = now_str()
      write_status(status)
      browser.close()
  print("Cadastro finalizado!")

if __name__ == "__main__": main()
