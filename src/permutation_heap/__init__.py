def swap(l, i, j):
    l[i], l[j] = l[j], l[i]
    return l


def generate(l, k):
    if k == 1:
        print(l)

    for i in range(0, k):
        generate(l, k - 1)

        if k % 2 == 1:
            l = swap(l, 0, k - 1)
        else:
            l = swap(l, 1, k - 1)


def main() -> None:
    print("Hello from permutation-heap!")
    list = [i for i in range(0, 10)]
    print(generate(list, len(list)))


if __name__ == "__main__":
    main()
