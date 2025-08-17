with open("demo.txt", "r") as f:
    count = 0
    while count <= 5:
        f.seek(0)  # Reset file pointer to beginning
        for x in f:
            print(x.strip())  # Optional: strip newline
            count += 1
            if count > 5:
                break
