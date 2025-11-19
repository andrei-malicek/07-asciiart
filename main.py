import sys
sys.setrecursionlimit(2000)


def artcode_i(s):
    if not s:
        return []
    chars = [s[0]]
    counts = [1]

    for k in range(1, len(s)):
        if s[k] == s[k - 1]:
            counts[-1] += 1
        else:
            chars.append(s[k])
            counts.append(1)

    return list(zip(chars, counts))


def artcode_r(s):
    if not s:
        return []
    count = 1
    while count < len(s) and s[count] == s[0]:
        count += 1
    return [(s[0], count)] + artcode_r(s[count:])


def main():
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))


if __name__ == "__main__":
    main()
