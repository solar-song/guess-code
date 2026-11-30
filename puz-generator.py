import random
from itertools import permutations, product

from puz3 import satisfies, count_matches  # reuse the solver's checker

DIGITS = "0123456789"


def find_solutions(clues, allow_repeats=False):
    """Brute-force every 4-digit code that satisfies all clues."""
    if allow_repeats:
        candidates = product(DIGITS, repeat=4)
    else:
        candidates = permutations(DIGITS, 4)

    solutions = []
    for digits in candidates:
        code = "".join(digits)
        if all(satisfies(code, g, d, p) for g, d, p in clues):
            solutions.append(code)
    return solutions


def random_code(allow_repeats=False):
    if allow_repeats:
        return "".join(random.choice(DIGITS) for _ in range(4))
    return "".join(random.sample(DIGITS, 4))


def make_spec(actual):
    """Return a random, non-trivial spec that is true for `actual` (0-4)."""
    while True:
        style = random.choice(["exact", "atleast", "atmost", "range"])
        if style == "exact":
            return str(actual)                              # "2"
        if style == "atleast" and actual >= 1:
            return f"{random.randint(1, actual)}+"          # "2+"
        if style == "atmost" and actual <= 3:
            return f"{random.randint(actual, 3)}-"          # "2-"
        if style == "range":
            lo = random.randint(0, actual)
            hi = random.randint(actual, 4)
            if (lo, hi) != (0, 4):                          # "0-4" tells nothing
                return f"{lo}-{hi}"                         # "1-3"


def generate_puzzle(min_clues=4, max_clues=5, allow_repeats=False,
                    pool_size=40, max_attempts=1000):
    """Return (secret_code, clues) where exactly one code satisfies all clues."""
    for _ in range(max_attempts):
        secret = random_code(allow_repeats)

        # 1. Build a pool of true clues about the secret, one per distinct guess
        pool, seen = [], {secret}
        while len(pool) < pool_size:
            guess = random_code(allow_repeats)
            if guess in seen:
                continue
            seen.add(guess)
            digits, positions = count_matches(secret, guess)
            pool.append((guess, make_spec(digits), make_spec(positions)))

        # 2. Greedily add clues that narrow the candidates until one remains
        remaining = find_solutions([], allow_repeats)
        chosen = []
        for clue in pool:
            if len(remaining) == 1:
                break
            narrowed = [c for c in remaining if satisfies(c, *clue)]
            if len(narrowed) < len(remaining):   # only keep informative clues
                chosen.append(clue)
                remaining = narrowed
        if len(remaining) != 1:
            continue

        # 3. Remove any clue that isn't needed for uniqueness
        i = 0
        while i < len(chosen):
            trial = chosen[:i] + chosen[i + 1:]
            if len(find_solutions(trial, allow_repeats)) == 1:
                chosen = trial
            else:
                i += 1
        if len(chosen) > max_clues:
            continue

        # 4. Pad with extra true clues up to the target size (uniqueness is kept)
        target = random.randint(min_clues, max_clues)
        spare = [c for c in pool if c not in chosen]
        while len(chosen) < target and spare:
            chosen.append(spare.pop())
        if len(chosen) < min_clues:
            continue

        # 5. Final brute-force check
        assert find_solutions(chosen, allow_repeats) == [secret]

        random.shuffle(chosen)
        return secret, chosen

    raise RuntimeError("Could not generate a puzzle; try again.")


if __name__ == "__main__":
    secret, clues = generate_puzzle(min_clues=4, max_clues=5)

    print("clues = [")
    for clue in clues:
        print(f"    {clue},")
    print("]")

    print("Unique solutions:", find_solutions(clues))
    print("Answer (hidden from players):", secret)
