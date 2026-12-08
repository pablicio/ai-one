import time

from diffusers import DPMSolverMultistepScheduler

from capivara.pronto import gera, pecas

modelo = pecas()
pndm = modelo[-1]
dpm = DPMSolverMultistepScheduler.from_config(pndm.config)
pedido = "a pixel art sword, game item, white background"
for nome, agenda, passos in (("PNDM", pndm, 25),
                             ("DPM", dpm, 10)):
    inicio = time.time()
    gera(modelo, pedido, passos=passos, semente=1,
         agenda=agenda)
    segundos = time.time() - inicio
    print(f"{nome}, {passos} passos: {segundos:.0f} s")
