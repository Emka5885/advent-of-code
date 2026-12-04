COLORS = "roygbv"

def part_one(data):
    counter = 0

    for barcode in data:
        unique_colors = {b for b in barcode if b in COLORS}

        # Fully unknown barcodes need only one instruction
        if not unique_colors:
            counter += 1
            continue

        minimum_colors = len(unique_colors)
        size = len(barcode)

        # Try different pattern lengths, starting with the shortest possible
        while minimum_colors <= size:
            found = True

            for c in range(minimum_colors):
                check = '?'

                # Check colors at repeating positions
                for i in range(c, size, minimum_colors):
                    if barcode[i] == '?':
                        continue

                    if check == '?':
                        check = barcode[i]
                    elif check != barcode[i]:
                        found = False
                        break

                if not found:
                    break

            # Stop when the shortest valid pattern is found
            if found:
                counter += minimum_colors
                break

            minimum_colors += 1

    return counter


def part_two(data):
    barcode = ""
    for b in data:
        barcode += b

    return part_one([barcode])