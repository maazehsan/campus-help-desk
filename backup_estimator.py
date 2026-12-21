"""Backup estimator for the Campus Computer Lab Help Desk (base version).

Asks for the number of files, each file size (MB), available storage (GB)
and network speed (Mbps), then says whether the backup fits and how long
it will take.
"""

MB_PER_GB = 1024  # 1 GB = 1024 MB (as required by the lab)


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


def main():
    print("Backup Estimator: ")
    file_count = read_number("Number of files: ", whole_number=True)

    # Loop to add up the sizes; zero and negative values are rejected.
    total_mb = 0.0
    for i in range(1, file_count + 1):
        total_mb += read_number(f"  Size of file {i} (MB): ")

    storage_gb = read_number("Available storage (GB): ")
    speed_mbps = read_number("Network speed (Mbps): ")

    total_gb = total_mb / MB_PER_GB
    seconds = (total_mb * 8) / speed_mbps   # time = (MB x 8) / Mbps

    print("\n--- Result ---")
    print(f"Total size : {total_mb:.2f} MB ({total_gb:.3f} GB)")
    print(f"Estimated time: {seconds:.0f} seconds")

    if total_gb <= storage_gb:
        print(f"The backup FITS. Space left: {storage_gb - total_gb:.3f} GB")
    else:
        print(f"The backup DOES NOT FIT. You need {total_gb - storage_gb:.3f} GB more storage.")


if __name__ == "__main__":
    main()
