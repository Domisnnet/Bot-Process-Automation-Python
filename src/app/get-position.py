import time
import pyautogui

print("Mova o mouse para a posicao desejada.")
print("Pressione Ctrl + C para parar.")
try:
  while True:
    x, y = pyautogui.position()
    print(f"Posicao atual: x={x}, y={y}", end="\r")
    time.sleep(0.5)
except KeyboardInterrupt:
  print("\nEncerrado pelo usuario.")
