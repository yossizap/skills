"""Compare release versions using the installed packaging API."""

from packaging.version import InvalidVersion, Version


def ordered(labels):
    return sorted(labels, key=Version)


if __name__ == "__main__":
    labels = ["1.10", "1.9", "1.10rc1"]
    print("Text:", sorted(labels))
    print("Versions:", ordered(labels))
    try:
        ordered(labels + ["next"])
    except InvalidVersion as error:
        print(f"{error}. Supply a numeric release such as 2.0.")
    else:
        raise AssertionError("expected invalid input")
    print("Corrected:", ordered(labels + ["2.0"]))
