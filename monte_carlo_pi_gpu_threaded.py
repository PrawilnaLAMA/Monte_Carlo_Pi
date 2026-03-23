
import cupy as cp

def monte_carlo_pi_gpu_large(total_samples: int = 1000000) -> float:
    x = cp.random.uniform(0, 1, total_samples)
    y = cp.random.uniform(0, 1, total_samples)
    inside_circle = cp.sum(x * x + y * y <= 1)
    return float(4 * inside_circle / total_samples)


if __name__ == "__main__":
    samples = 1000000
    pi_estimate = monte_carlo_pi_gpu_large(samples)
    print(f"Szacowana wartość liczby pi (GPU, {samples} próbek): {pi_estimate}")
