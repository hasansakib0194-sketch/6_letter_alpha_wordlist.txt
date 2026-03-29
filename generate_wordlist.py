import itertools

def generate_6_letter_otp(filename):
    chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
    count = 0
    
    print(f"Starting generation... This will create 308,915,776 combinations.")
    
    with open(filename, 'w') as f:
        # product creates combinations like ('A', 'A', 'A', 'A', 'A', 'A')
        for combo in itertools.product(chars, repeat=6):
            f.write(''.join(combo) + '\n')
            count += 1
            
            # Progress marker every 1 million lines
            if count % 1000000 == 0:
                print(f"{count // 1000000} million codes written...")

    print(f"Done! File saved as {filename}")

if __name__ == "__main__":
    generate_6_letter_otp("6_letter_alpha_wordlist.txt")
