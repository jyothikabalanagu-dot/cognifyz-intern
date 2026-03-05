import os
from datetime import datetime

def generate_fibonacci(n):
    sequence = []

    if n <= 0:
        return sequence
    elif n == 1:
        return [0]
    else:
        sequence = [0, 1]
        for i in range(2, n):
            next_number = sequence[i - 1] + sequence[i - 2]
            sequence.append(next_number)
        return sequence


def main():
    print("Fibonacci Sequence Generator")

    while True:
        try:
            terms = int(input("Enter the number of terms: "))
            if terms <= 0:
                print("Please enter a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter a valid integer.")

    fibonacci_sequence = generate_fibonacci(terms)

    print("Fibonacci Sequence:")
    for num in fibonacci_sequence:
        print(num, end=" ")

    # Create output folder if not exists
    if not os.path.exists("output"):
        os.makedirs("output")

    # Save results to file
    with open("output/fibonacci_result.txt", "w") as file:
        file.write("Fibonacci Sequence Generator\n")
        file.write(f"Date & Time: {datetime.now()}\n\n")
        file.write(f"Number of Terms: {terms}\n")
        file.write("Fibonacci Sequence:\n")
        file.write(" ".join(map(str, fibonacci_sequence)))

    print("\n\nResult saved in output/fibonacci_result.txt")


if __name__ == "__main__":
    main()