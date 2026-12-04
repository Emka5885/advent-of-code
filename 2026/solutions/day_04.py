COLORS = "roygbv"

def part_one(data):
    barcodes = [barcode for barcode in data]

    counter = 0
    for barcode in barcodes:
        color = {i : b for i, b in enumerate(barcode) if b in COLORS}
        unicall_colors = set(color.values())
        if not color:
            counter += 1
            continue

        minimum_colors = len(unicall_colors)
        size = len(barcode)
        while minimum_colors <= size:
            found = True
            for c in range(minimum_colors):
                check = '?'
                for i in range(c, size, minimum_colors):
                    if check != '?' and check != barcode[i] and barcode[i] != '?':
                        found = False
                        break
                    if check == '?':
                        check = barcode[i]
            if found:
                counter += minimum_colors
                break
            else:
                minimum_colors += 1

    return counter