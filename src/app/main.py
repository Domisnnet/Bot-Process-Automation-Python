import pyautogui
import time
import pandas as pd
from pathlib import Path

pyautogui.PAUSE = 0.5
pyautogui.FAILSAFE = True

COORD_CHROME_TASKBAR = (516, 746)
COORD_CHROME_WINDOW = (583, 373)
COORD_CODE_FIELD = (653, 294)
COORD_LOGIN_FIELD = (408, 404)
LOGIN_URL = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
BASE_DIR = Path(__file__).resolve().parents[2]
CSV_PATH = BASE_DIR / "src" / "data" / "produtos.csv"

def open_browser():
  pyautogui.click(COORD_CHROME_TASKBAR)
  time.sleep(0.5)
  pyautogui.click(COORD_CHROME_WINDOW)
  pyautogui.write(LOGIN_URL)
  pyautogui.press("enter")
  time.sleep(3)

def do_login(email, password):
  pyautogui.click(COORD_LOGIN_FIELD)
  time.sleep(2)
  pyautogui.press("tab")
  pyautogui.write(email)
  pyautogui.press("tab")
  pyautogui.write(password)
  pyautogui.press("enter")
  time.sleep(3)

def register_products(table):
  for row in table.index:
    pyautogui.click(COORD_CODE_FIELD)
    code = str(table.loc[row, "codigo"])
    brand = str(table.loc[row, "marca"])
    product_type = str(table.loc[row, "tipo"])
    category = str(table.loc[row, "categoria"])
    unit_price = str(table.loc[row, "preco_unitario"])
    cost = str(table.loc[row, "custo"])
    notes = table.loc[row, "obs"]
    pyautogui.write(code)
    pyautogui.press("tab")
    pyautogui.write(brand)
    pyautogui.press("tab")
    pyautogui.write(product_type)
    pyautogui.press("tab")
    pyautogui.write(category)
    pyautogui.press("tab")
    pyautogui.write(unit_price)
    pyautogui.press("tab")
    pyautogui.write(cost)
    pyautogui.press("tab")
    if not pd.isna(notes):
      pyautogui.write(str(notes))
    pyautogui.press("tab")
    pyautogui.press("enter")
    time.sleep(1)
    pyautogui.scroll(5000)

if __name__ == "__main__":
  user_email = input("Digite seu e-mail: ")
  user_password = input("Digite sua senha: ")
  open_browser()
  do_login(user_email, user_password)
  print(f"Lendo CSV em: {CSV_PATH}")
  products_table = pd.read_csv(CSV_PATH)
  print(products_table)
  register_products(products_table)
  print("Cadastro finalizado!")
  