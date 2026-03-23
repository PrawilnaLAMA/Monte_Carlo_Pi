import random
import concurrent.futures

def monte_carlo_pi_worker(num_samples: int) -> int:
    inside_circle = 0
    for _ in range(num_samples):
        x = random.uniform(0, 1)
        y = random.uniform(0, 1)
        if x * x + y * y <= 1:
            inside_circle += 1
    return inside_circle

def monte_carlo_pi_multithreaded(total_samples: int = 1000000, num_threads: int = 8) -> float:
    samples_per_thread = total_samples // num_threads
    with concurrent.futures.ThreadPoolExecutor(max_workers=num_threads) as executor:
        futures = [executor.submit(monte_carlo_pi_worker, samples_per_thread) for _ in range(num_threads)]
        results = [f.result() for f in futures]
    inside_circle = sum(results)
    # Jeśli total_samples nie dzieli się równo, dodaj resztę do jednego wątku
    remainder = total_samples % num_threads
    if remainder:
        inside_circle += monte_carlo_pi_worker(remainder)
    return 4 * inside_circle / total_samples

if __name__ == "__main__":
    samples = 100000000
    threads = 8  # liczba rdzeni CPU
    pi_estimate = monte_carlo_pi_multithreaded(samples, threads)
    print(f"Szacowana wartość liczby pi (multithreaded, {samples} próbek, {threads} wątków): {pi_estimate}")
