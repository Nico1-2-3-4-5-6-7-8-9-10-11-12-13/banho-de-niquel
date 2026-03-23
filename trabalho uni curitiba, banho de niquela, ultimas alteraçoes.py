
from matplotlib import colorizer
import numpy as np
import matplotlib as map 
import matplotlib.pyplot as image 

import matplotlib.animation as anim

#declarando variaveis

#variaveis do banho de niquel
pH_peca = 4
tempe = 60
densidade_corrente = 5
#definindo os graficos
#particulas de niquel
data = {
        "part_anodo": np.arange(50,75),
        "x": np.random.choice([-50, 50], 100)+np.random.normal(-2, 2, 100),
        "y": np.random.choice([-50, 50], 100)+np.random.normal(-2, 2, 100),
        "tam": np.random.randint(25, 50, 100),
        }
#peça banhada
data_2 = {
        "part_catodo": np.arange(25,50),
        "x": np.random.choice([-2, 2], 100)+np.random.normal(-1, 1, 100),
        "y": np.random.choice([-2, 2], 100)+np.random.normal(-1, 1, 100),
        "tam": np.random.randint(25, 50, 100),
        }
#definindo a janela e o local dos graficos
fig = image.figure(layout="constrained",figsize=(8, 5.5))
axs = fig.subplot_mosaic(
        [
        ['pH da peça', 'tanque'],
        ['temperatura', 'tanque'],
        ['densidade da corrente', 'tanque']
        ]
)
#setando os titulos
axs['pH da peça'].set_title('pH da peça')
axs['temperatura'].set_title('temperatura')
axs['densidade da corrente'].set_title('densidade da corrente')
axs['tanque'].set_title('tanque')



#graficos das informaçoes da peça
linha1, = axs['pH da peça'].barh(1, 0, color="orange")
linha2, = axs['temperatura'].barh(1, 0, color="red")
linha3, = axs['densidade da corrente'].barh(1, 0, color="yellow")

#imagem do banho de niquel
x = np.diff(data["x"],0)
y = np.diff(data["y"],0)
xd = np.diff(data_2["x"],0)
yd = np.diff(data_2["y"],0)
parts = axs['tanque'].scatter('x', 'y', c='gray', s='tam', data=data)
axs['tanque'].scatter('x', 'y', c='orange', s='tam', data=data_2)
axs['tanque'].set_xlabel('x')
axs['tanque'].set_ylabel('y')

#animaçao do banho
def anim_tanque(i):
        deltax = np.linspace(x[i],xd[i],100)
        deltay = np.linspace(y[i],yd[i],100)
        
        data[1] = deltax
        data[2] = deltay
        
        parts = axs['tanque'].scatter('x', 'y', c='gray', s="tam", data=data)
        parts.set_offsets((deltax[i], deltay[i]))
        return (parts)



linha1, = axs['pH da peça'].barh(1, pH_peca, color="orange")
linha2, = axs['temperatura'].barh(1, tempe, color="red")
linha3, = axs['densidade da corrente'].barh(1, densidade_corrente, color="yellow")

ani2 = anim.FuncAnimation(fig, anim_tanque, frames=200, interval=100)
image.show()

