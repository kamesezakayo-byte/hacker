# created by Mr_system
# categories: web penetester

import time
import pyautogui as pg
import pyperclip

# KUREKEBISHA: Ujumbe uwekwe kwenye alama za nukuu ""
message = "hero IAM Mr_ system learn cybersecurity and ethical hacking"

# KUREKEBISHA: Maandishi ya print yawekwe kwenye alama za nukuu ""
print("Fungua chat na u-click ndani ya sehemu ya kuandika ujumbe...")
print("Unazo sekunde 5 za kujiandaa!")
time.sleep(5)

# KUREKEBISHA: Ikiwa unataka mara 50, weka range(50) badala ya 100000
# PIA: Hakikisha mistari ya chini imesogezwa mbele (Indentation)
for i in range(50):
    # Copy ujumbe kwenye clipboard
    pyperclip.copy(message)

    # Paste ujumbe (Ctrl + V)
    pg.hotkey('ctrl', 'v')
    time.sleep(0.1)

    # Bonyeza Enter kutuma
    pg.press('enter')
    time.sleep(0.2) # Muda mdogo wa kusubiri kati ya kila ujumbe

print("Imemaliza kutuma ujumbe mara 50")
