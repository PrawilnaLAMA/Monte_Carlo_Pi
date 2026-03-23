import cupy as cp
import matplotlib.pyplot as plt

def monte_carlo_pi_gpu_visualize(num_samples: int = 10000):
    x = cp.random.uniform(0, 1, num_samples)
    y = cp.random.uniform(0, 1, num_samples)
    mask = x * x + y * y <= 1
    inside_x = cp.asnumpy(x[mask])
    inside_y = cp.asnumpy(y[mask])
    outside_x = cp.asnumpy(x[~mask])
    outside_y = cp.asnumpy(y[~mask])
    pi_estimate = 4 * mask.sum().item() / num_samples
    plt.figure(figsize=(6, 6))
    plt.scatter(inside_x, inside_y, color='blue', s=1, label='Wewnątrz okręgu')
    plt.scatter(outside_x, outside_y, color='red', s=1, label='Poza okręgiem')
    circle = plt.Circle((0, 0), 1, color='black', fill=False)
    plt.gca().add_patch(circle)
    plt.gca().set_aspect('equal')
    plt.title(f"Monte Carlo Pi (GPU)\nSzacowanie pi: {pi_estimate}")
    plt.legend()
    plt.xlabel('x')
    plt.ylabel('y')
    plt.xlim(0, 1)
    plt.ylim(0, 1)
    plt.show()
    return pi_estimate

if __name__ == "__main__":
    monte_carlo_pi_gpu_visualize(10000)
