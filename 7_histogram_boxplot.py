import matplotlib.pyplot as plt

data = [10,20,20,30,40,50]

plt.hist(data)
plt.title("Histogram")
plt.show()

plt.boxplot(data)
plt.title("Box Plot")
plt.show()
