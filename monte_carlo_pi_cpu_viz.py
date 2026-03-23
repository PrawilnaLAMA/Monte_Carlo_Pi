import random
import matplotlib.pyplot as plt

def monte_carlo_pi_cpu_visualize(num_samples: int = 10000):
    inside_x = []
    inside_y = []
    outside_x = []
    outside_y = []
    inside_circle = 0
    for _ in range(num_samples):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        if x * x + y * y <= 1:
            inside_circle += 1
            inside_x.append(x)
            inside_y.append(y)
        else:
            outside_x.append(x)
            outside_y.append(y)
    pi_estimate = 4 * inside_circle / num_samples
    plt.figure(figsize=(6, 6))
    plt.scatter(inside_x, inside_y, color='blue', s=1, label='Wewnątrz okręgu')
    plt.scatter(outside_x, outside_y, color='red', s=1, label='Poza okręgiem')
    circle = plt.Circle((0, 0), 1, color='black', fill=False)
    plt.gca().add_patch(circle)
    plt.gca().set_aspect('equal')
    plt.title(f"Monte Carlo Pi (CPU)\nSzacowanie pi: {pi_estimate}")
    plt.legend()
    plt.xlabel('x')
    plt.ylabel('y')
    plt.xlim(0, 1)
    plt.ylim(0, 1)
    plt.show()
    return pi_estimate

if __name__ == "__main__":
    monte_carlo_pi_cpu_visualize(1000000)
