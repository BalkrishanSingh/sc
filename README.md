# Soft Computing Practicals (SC)

Temporary repository for quick access to Soft Computing practicals (Practicals 1–10; semester project excluded).

- **Browse in browser:** https://github.com/BalkrishanSingh/sc
- **Read this index via curl:**
  ```bash
  curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/README.md
  ```
- **Download all practicals as a zip/tarball:**
  ```bash
  curl -sL https://github.com/BalkrishanSingh/sc/archive/refs/heads/main.tar.gz | tar -xz
  ```

---

## Practicals Index

| # | File | Topic & Description | Quick `curl` |
|---|------|---------------------|--------------|
| 1 | `01_crisp_vs_fuzzy.py` | **Crisp vs Fuzzy Membership** — Compares crisp thermostat threshold (`>= 26°C`) against gradual triangular/linear fuzzy membership for "Warm Room" (`20°C–30°C`). | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/01_crisp_vs_fuzzy.py` |
| 2 | `02_fuzzy_sets_relations.py` | **Fuzzy Sets & Relations** — Implements fuzzy union, intersection, complement, difference, Cartesian product (`R = A × B`, `S = B × C`), and max-min composition (`T = R ∘ S`). | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/02_fuzzy_sets_relations.py` |
| 3 | `03_ga_lifecycle.py` | **Genetic Algorithm Life Cycle** — Maximizes `f(x) = x²` for `x ∈ [0, 31]` using 5-bit binary chromosomes, roulette wheel selection, single-point crossover, and bit-flip mutation. | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/03_ga_lifecycle.py` |
| 4 | `04_tsp_ga.py` | **Travelling Salesman Problem (GA)** — Finds the shortest round-trip tour across 6 cities (`A–F`) using permutation chromosomes, tournament selection, ordered crossover, swap mutation, and elitism. | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/04_tsp_ga.py` |
| 5 | `05_perceptron_and.py` | **Perceptron Training (AND Gate)** — Trains a single-layer perceptron on binary AND truth table (`0/1`) with step activation until zero epoch errors. | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/05_perceptron_and.py` |
| 6 | `06_hebb_and.py` | **Hebb's Rule (AND Gate)** — Single-pass Hebbian weight and bias update (`Δw = x·t`, `Δb = t`) on bipolar AND gate (`-1 / +1`). | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/06_hebb_and.py` |
| 7 | `07_delta_rule_and.py` | **Delta Rule / LMS (AND Gate)** — Widrow-Hoff / Least Mean Squares linear training over 10 epochs on bipolar AND inputs and targets. | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/07_delta_rule_and.py` |
| 8 | `08_backprop_xor.py` | **Backpropagation (XOR Gate)** — 2-2-1 Multi-Layer Perceptron with sigmoid activation trained for 10,000 epochs to solve the non-linear XOR gate. | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/08_backprop_xor.py` |
| 9 | `09_ebpa_momentum.py` | **EBPA with Momentum (3-bit Odd Parity)** — 3-4-1 MLP trained with Error Backpropagation + momentum (`α = 0.35`) for 12,000 epochs on the 3-input odd parity problem. | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/09_ebpa_momentum.py` |
| 10 | `10_cpn.py` | **Counter Propagation Network (CPN)** — Forward-only CPN combining unsupervised Kohonen winner-take-all clustering with supervised Grossberg outstar associative mapping. | `curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/10_cpn.py` |

---

## Run any practical directly

```bash
curl -sL https://raw.githubusercontent.com/BalkrishanSingh/sc/main/01_crisp_vs_fuzzy.py | python3
```

## Cleanup (when done)

```bash
gh repo delete BalkrishanSingh/sc --yes
```
