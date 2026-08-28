import matplotlib.pyplot as plt

# Plot for interpolation for different routes
def plot_interpolation(distance, height, interpolation_node, interpolation_node_value, result, title):
    plt.figure(figsize=(16, 8))
    plt.plot(distance, height, label="Dane wejściowe")
    plt.plot(interpolation_node, interpolation_node_value, marker='x', color='black', linestyle='', mew=2, label="Węzły interpolacji")
    plt.plot(distance, result, label="Interpolacja")
    plt.title(title)
    plt.xlabel("Odległość [m]")
    plt.ylabel("Wzniesienie [m]")
    plt.yscale("log")
    plt.legend(loc="upper right")
    plt.grid()
   #plt.savefig("plots/" + title + ".png")
    plt.show()


