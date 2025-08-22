import torch
import numpy as np

import matplotlib.pyplot as plt

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

r = 1

import torch
import numpy as np

import matplotlib.pyplot as plt

device = torch.device('cuda' if torch.cuda.is_available() else 'cpu')

# Part 2.1 (code also provided, how neat)

# Y, X = np.mgrid[-0.4:0.0:0.0005, -1.0:-0.5:0.0005]
Y, X = np.mgrid[-1.3:1.3:0.005, -1.0:2.0:0.005]


x = torch.Tensor(X)
y = torch.Tensor(Y)
z = torch.complex(x, y) #important!
zs = z.clone() #Updated!
ns = torch.zeros_like(z)
c = -0.5 + 1j
k = 1

z = z.to(device)
zs = zs.to(device)
ns = ns.to(device)

#Mandelbrot Set
for i in range(200):
#Compute the new values of z: z^2 + x
    zs_ = np.cos(zs) + c
    # Logistic Map line:
    # zs_ = r * zs * (1 - zs)
    #Have we diverged with this new value?
    not_diverged = torch.abs(zs_) < 4.0
    #Update variables to compute
    ns += not_diverged
    zs = zs_

fig = plt.figure(figsize=(16,10))

def processFractal(a):
    """
    Display an array of iteration counts as a
    colorful picture of a fractal.
    """
    a_cyclic = (6.28*a/20.0).reshape(list(a.shape)+[1])
    img = np.concatenate([10+20*np.cos(a_cyclic),
    30+50*np.sin(a_cyclic),
    155-80*np.cos(a_cyclic)], 2)
    img[a==a.max()] = 0
    a = img
    a = np.uint8(np.clip(a, 0, 255))
    return a

plt.imshow(processFractal(ns.cpu().numpy()))
plt.tight_layout(pad=0)
plt.show()

# Bonus logistic map using incorrect implementation.

def chaos(y):
    """Calulate logistic map value

    Args:
        b (_type_): _description_
    """
    ynow = r * y * (1 - y)
    return ynow

# Part 2.1 (code also provided, how neat)

Y, X = np.mgrid[-1.3:1.3:0.005, -2:1:0.005]

x = torch.Tensor(X)
y = torch.Tensor(Y)
z = torch.complex(x, y) #important!
zs = z.clone() #Updated!
ns = torch.zeros_like(z)

c = 3000000
y = 0.5
xs = []
ys = []
for i in range(c):
    # print(y, r)

    xs.append(r)
    ys.append(y)
    
    y = chaos(y)
    r += 3/c

    # print(y, r)

    
    # z = input("Continue?")
    

fig = plt.figure(figsize=(16,10))

# plt.plot(xs, ys)
# plt.show()

plt.plot(xs, ys, '^', alpha=0.4, markersize = 0.013)
plt.axis('on')
plt.show()