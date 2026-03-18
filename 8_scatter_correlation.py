import matplotlib.pyplot as plt
import numpy as np

x = [1,2,3,4,5]
y = [2,4,5,4,5]

plt.scatter(x,y)
plt.show()

print("Correlation:", np.corrcoef(x,y))
