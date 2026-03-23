import random

def monte_carlo_pi_cpu(num_samples: int = 1000000) -> float:
    inside_circle = 0
    for _ in range(num_samples):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        if x * x + y * y <= 1:
            inside_circle += 1
    return 4 * inside_circle / num_samples

if __name__ == "__main__":
    samples = 100000000
    pi_estimate = monte_carlo_pi_cpu(samples)
    print(f"Szacowana wartość liczby pi (CPU, {samples} próbek): {pi_estimate}")
