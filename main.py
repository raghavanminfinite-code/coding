import argparse


def list_primes(limit):
	if limit < 2:
		return []
	sieve = bytearray(b"\x01") * (limit + 1)
	sieve[0:2] = b"\x00\x00"
	m = int(limit ** 0.5)
	for p in range(2, m + 1):
		if sieve[p]:
			s = p * p
			sieve[s : limit + 1 : p] = b"\x00" * (((limit - s) // p) + 1)
	return [i for i, v in enumerate(sieve) if v]


def is_prime(n):
	if n < 2:
		return False
	if n % 2 == 0:
		return n == 2
	if n % 3 == 0:
		return n == 3
	r = int(n ** 0.5)
	f = 5
	while f <= r:
		if n % f == 0 or n % (f + 2) == 0:
			return False
		f += 6
	return True


def parse_args():
	p = argparse.ArgumentParser()
	p.add_argument("limit", nargs="?", type=int, default=100)
	return p.parse_args()


def main():
	args = parse_args()
	for p in list_primes(args.limit):
		print(p)


if __name__ == "__main__":
	main()

