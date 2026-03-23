# Monte Carlo Pi

Ten projekt zawiera dwa programy do szacowania liczby pi metodą Monte Carlo:
- Wersja CPU (Python, random)
- Wersja GPU (Python, CuPy)

Dodatkowo dostępne są wizualizacje procesu dla obu wersji.

## Wymagania

- Python 3.8+
- matplotlib
- (GPU) cupy (dla wersji GPU, wymagana karta graficzna NVIDIA z obsługą CUDA)

Instalacja wymaganych bibliotek:

```bash
pip install -r requirements.txt
```

## Uruchamianie

### Wersja CPU (bez wizualizacji)
```bash
python monte_carlo_pi_cpu.py
```

### Wersja CPU z wizualizacją
```bash
python monte_carlo_pi_cpu_viz.py
```

### Wersja GPU (bez wizualizacji)
```bash
python monte_carlo_pi_gpu.py
```

### Wersja GPU z wizualizacją
```bash
python monte_carlo_pi_gpu_viz.py
```

## Pliki
- `monte_carlo_pi_cpu.py` — wersja CPU
- `monte_carlo_pi_cpu_viz.py` — wersja CPU z wizualizacją
- `monte_carlo_pi_gpu.py` — wersja GPU (CuPy)
- `monte_carlo_pi_gpu_viz.py` — wersja GPU z wizualizacją
