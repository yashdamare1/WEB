class Calculator:
    def __init__(self):
        self.result = 0

    def add(self, num):
        self.result += num

    def subtract(self, num):
        self.result -= num

    def multiply(self, num):
        self.result *= num

    def divide(self, num):
        if num == 0:
            print("Error: Division by zero")
        else:
            self.result /= num

    def clear(self):
        self.result = 0

    def get_result(self):
        return self.result


def main():
    calc = Calculator()

    while True:
        print("\nCalculator Menu:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Clear")
        print("6. Get Result")
        print("7. Exit")

        choice = input("Enter your choice (1-7): ")

        if choice == '7':
            print("Exiting...")
            break

        if choice in ['1', '2', '3', '4']:
            try:
                num = float(input("Enter a number: "))
            except ValueError:
                print("Invalid input. Please enter a number.")
                continue

        if choice == '1':
            calc.add(num)
        elif choice == '2':
            calc.subtract(num)
        elif choice == '3':
            calc.multiply(num)
        elif choice == '4':
            calc.divide(num)
        elif choice == '5':
            calc.clear()
            print("Result cleared.")
        elif choice == '6':
            print("Result:", calc.get_result())
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")


if __name__ == "__main__":
    main()
