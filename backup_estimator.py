"""Backup estimator for the Campus Computer Lab Help Desk (final version).

Asks for the number of files, each file size (MB), available storage (GB)
and network speed (Mbps), then says whether the backup fits and how long
it will take.

Own feature: number of backup copies + a low-space warning.
"""

MB_PER_GB = 1024          # 1 GB = 1024 MB (as required by the lab)
LOW_SPACE_PERCENT = 10    # warn if less than 10% of storage is left


def read_number(prompt, whole_number=False):
    """Keep asking until the user types a number greater than zero."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text) if whole_number else float(text)
        except ValueError:
            print("  Invalid input: please type a number.")
            continue
        if value <= 0:
            print("  Invalid input: the value must be greater than zero.")
            continue
        return value


def format_time(seconds):
    """Turn seconds into 'Xh Ym Zs' for easier reading."""
    seconds = round(seconds)
    hours, rest = divmod(seconds, 3600)
    minutes, secs = divmod(rest, 60)
    return f"{hours}h {minutes}m {secs}s"


def main():
    print("Backup Estimator: ")
    file_count = read_number("Number of files: ", whole_number=True)

    # Loop to add up the sizes; zero and negative values are rejected.
    total_mb = 0.0
    for i in range(1, file_count + 1):
        total_mb += read_number(f"  Size of file {i} (MB): ")

    storage_gb = read_number("Available storage (GB): ")
    speed_mbps = read_number("Network speed (Mbps): ")
    copies = read_number("Number of backup copies (own feature): ", whole_number=True)

    total_gb = total_mb / MB_PER_GB
    needed_gb = total_gb * copies
    seconds = (total_mb * 8) / speed_mbps * copies   # time = (MB x 8) / Mbps

    print("\n--- Result ---")
    print(f"Total size of one copy : {total_mb:.2f} MB ({total_gb:.3f} GB)")
    print(f"Space needed for {copies} copy/copies: {needed_gb:.3f} GB")
    print(f"Estimated time         : {seconds:.0f} seconds ({format_time(seconds)})")

    if needed_gb <= storage_gb:
        left_gb = storage_gb - needed_gb
        print(f"The backup FITS. Space left: {left_gb:.3f} GB")
        if left_gb < storage_gb * LOW_SPACE_PERCENT / 100:
            print(f"WARNING: low space! Less than {LOW_SPACE_PERCENT}% of storage will remain.")
    else:
        short_gb = needed_gb - storage_gb
        print(f"The backup DOES NOT FIT. You need {short_gb:.3f} GB more storage.")


if __name__ == "__main__":
    main()
