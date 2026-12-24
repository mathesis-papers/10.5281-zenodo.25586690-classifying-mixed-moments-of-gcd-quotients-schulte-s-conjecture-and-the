import argparse
from itertools import product
from math import prod
from collections import Counter
import json
from math import gcd, isqrt
from pathlib import Path


EXPECTED_ROW_SUMS = [
    1, 5, 13, 25, 41, 65, 85, 121, 157, 205,
    221, 325, 313, 425, 533, 569, 545, 785, 685, 1025,
]
EXPECTED_TRIANGLE = [
    [1], [3, 2], [5, 5, 3], [8, 5, 8, 4],
    [9, 9, 9, 9, 5], [15, 10, 9, 10, 15, 6],
    [13, 13, 13, 13, 13, 13, 7], [20, 12, 20, 9, 20, 12, 20, 8],
    [21, 21, 11, 21, 21, 11, 21, 21, 9],
    [27, 18, 27, 18, 15, 18, 27, 18, 27, 10],
    [21, 21, 21, 21, 21, 21, 21, 21, 21, 21, 11],
    [40, 25, 24, 20, 40, 15, 40, 20, 24, 25, 40, 12],
]


def divisors(number):
    return [divisor for divisor in range(1, number + 1) if number % divisor == 0]


def totient(number):
    return sum(gcd(residue, number) == 1 for residue in range(1, number + 1))


def moebius(number):
    remaining = number
    parity = 0
    for prime in range(2, isqrt(number) + 1):
        if remaining % prime:
            continue
        remaining //= prime
        parity += 1
        if remaining % prime == 0:
            return 0
        while remaining % prime == 0:
            remaining //= prime
    if remaining > 1:
        parity += 1
    return (-1) ** parity


def sigma(number, exponent):
    return sum(divisor ** exponent for divisor in divisors(number))


def chains():
    tuples = vectors = 0
    for r in range(1, 5):
        powers = list(product(range(5), repeat=r))
        moments = {a: [] for a in powers}
        for n in range(1, 17):
            hist = Counter()
            for x in product(range(1, n+1), repeat=r):
                g, q = n, []
                for t in x:
                    h = gcd(g, t)
                    q.append(g // h)
                    g = h
                hist[tuple(q)] += 1
                tuples += 1
            assert hist == {d: prod(totient(v)*v**(r-1-j) for j,v in enumerate(d))
                            for d in product(divisors(n), repeat=r) if n % prod(d) == 0}
            for a in powers:
                moments[a].append(sum(c * prod(v**e for v,e in zip(d,a))
                                      for d,c in hist.items()))
            for b in range(1, r+1):
                total = sum(c * prod(d)**b for d,c in hist.items())
                assert total == sum(c * prod(d[r-b:])**r for d,c in hist.items())
                assert total == sum(moebius(n//d)*(n//d)**b*sigma(d, r+b) for d in divisors(n))
        forward, backward = {}, {}
        for a, values in moments.items():
            key = tuple(sorted(e+r-1-j for j,e in enumerate(a)))
            assert forward.setdefault(key, values) == values
            assert backward.setdefault(tuple(values), key) == key
            vectors += 1
    return dict(lengths=[1,2,3,4], moduli=[1,16], exponent_range=[0,4],
                tuples=tuples, exponent_vectors=vectors)


def check(limit):
    divisor_sets = {number: divisors(number) for number in range(1, limit + 1)}
    phi = {number: totient(number) for number in range(1, limit + 1)}
    order_sums = {
        number: sum(divisor * phi[divisor] for divisor in divisor_sets[number])
        for number in range(1, limit + 1)
    }
    weighted_values = {name: {} for name in ['one', 'identity', 'square', 'moebius', 'totient']}
    weight_functions = {
        'one': lambda argument: 1,
        'identity': lambda argument: argument,
        'square': lambda argument: argument * argument,
        'moebius': moebius,
        'totient': phi.__getitem__,
    }
    quotient_tests = 0
    pair_count = 0
    triangle_tests = 0
    for modulus in range(1, limit + 1):
        counts = Counter()
        triangle = [0] * modulus
        reciprocal_gcd_sum = 0
        for row in range(1, modulus + 1):
            numerator = gcd(row, modulus)
            for column in range(1, modulus + 1):
                denominator = gcd(gcd(row, column), modulus)
                assert denominator > 0 and numerator % denominator == 0
                quotient = numerator // denominator
                assert quotient > 0 and modulus % quotient == 0
                counts[quotient] += 1
                triangle[column - 1] += quotient
                reciprocal_gcd_sum += modulus // denominator
                pair_count += 1
        for candidate in range(1, modulus + 1):
            expected = phi[candidate] * order_sums[modulus // candidate] if modulus % candidate == 0 else 0
            assert counts[candidate] == expected, ('quotient multiplicity', modulus, candidate)
            quotient_tests += 1
        assert sum(counts.values()) == modulus * modulus
        for name, weight in weight_functions.items():
            actual = sum(multiplicity * weight(argument) for argument, multiplicity in counts.items())
            expected = sum(weight(divisor) * phi[divisor] * order_sums[modulus // divisor] for divisor in divisor_sets[modulus])
            assert actual == expected, ('weighted identity', name, modulus)
            weighted_values[name][modulus] = actual
        assert weighted_values['square'][modulus] == reciprocal_gcd_sum
        for component in [lambda argument: argument * argument - argument + 1, lambda argument: 3 * argument - 2]:
            actual = sum(multiplicity * component(argument) for argument, multiplicity in counts.items())
            expected = sum(component(divisor) * phi[divisor] * order_sums[modulus // divisor] for divisor in divisor_sets[modulus])
            assert actual == expected, ('Gaussian integer weight', modulus)
        for column in range(1, modulus + 1):
            expected = sum(phi[modulus // divisor] * (divisor // gcd(divisor, column)) for divisor in divisor_sets[modulus])
            assert triangle[column - 1] == expected
            triangle_tests += 1
        assert triangle[-1] == modulus
        assert triangle[0] == sum(divisor * phi[modulus // divisor] for divisor in divisor_sets[modulus])
        assert all(triangle[column - 1] == triangle[modulus - column - 1] for column in range(1, modulus))
        assert order_sums[modulus] * sigma(modulus * modulus, 1) == sigma(modulus * modulus, 2)
        if modulus <= len(EXPECTED_TRIANGLE):
            assert triangle == EXPECTED_TRIANGLE[modulus - 1]
        if modulus <= len(EXPECTED_ROW_SUMS):
            assert sum(triangle) == EXPECTED_ROW_SUMS[modulus - 1]
    coprime_tests = 0
    for values in weighted_values.values():
        assert values[1] == 1
        for left in range(1, limit + 1):
            for right in range(1, limit // left + 1):
                if gcd(left, right) == 1:
                    assert values[left * right] == values[left] * values[right]
                    coprime_tests += 1
    prime_power_tests = 0
    for prime in range(2, limit + 1):
        if phi[prime] != prime - 1:
            continue
        exponent = 0
        power = 1
        while power <= limit:
            assert (prime + 1) * order_sums[power] == prime ** (2 * exponent + 1) + 1
            expected_numerator = prime ** (2 * exponent) * ((exponent + 1) * prime * prime + 2 * prime - exponent) + 1
            assert weighted_values['identity'][power] * (prime + 1) ** 2 == expected_numerator
            prime_power_tests += 1
            exponent += 1
            power *= prime
    return {
        'chains_inclusive_ranges': chains(),
        'status': 'pass',
        'arithmetic': 'Exact integers; complex weights represented by integer real and imaginary components.',
        'moduli': {'minimum': 1, 'maximum': limit},
        'ordered_pairs': pair_count,
        'quotient_multiplicity_equalities': quotient_tests,
        'triangle_equalities': triangle_tests,
        'coprime_multiplicativity_equalities': coprime_tests,
        'prime_power_cases': prime_power_tests,
        'oeis_triangle_rows': len(EXPECTED_TRIANGLE),
        'oeis_row_sum_terms': len(EXPECTED_ROW_SUMS),
        'quadratic_double_sum_equalities': limit,
        'scope': 'Finite comparisons for the stated ranges; the all-positive-integer identities have written proofs in note.tex.',
    }


def main():
    if not __debug__:
        raise RuntimeError('Enable Python assertions.')
    parser = argparse.ArgumentParser(description='Exact finite checks for the gcd-quotient identities.')
    parser.add_argument('--limit', type=int, default=160)
    parser.add_argument('--output', type=Path)
    arguments = parser.parse_args()
    if arguments.limit < len(EXPECTED_ROW_SUMS):
        parser.error('--limit must be at least 20')
    result = check(arguments.limit)
    text = json.dumps(result, indent=2, sort_keys=True) + '\n'
    if arguments.output:
        arguments.output.write_text(text)
    print(text, end='')


if __name__ == '__main__':
    main()
