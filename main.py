"""One-line excuse from a Wi-Fi router with a nemesis."""

LINE = (
    "It wasn't me, it was the microwave auditioning "
    "for a job as my nemesis again."
)


def main() -> None:
    assert len(LINE) <= 160, "one-liner must fit the 160-character cap"
    print(LINE)


if __name__ == "__main__":
    main()
