import numpy as np

class DataAnalytics:

    def __init__(self):
        self.array = None   
    def main_menu(self):
        while True:
            print("===============================")
            print("Welcome to the NumPy Analyzer!")
            print("===============================")
            print("Choose an option:")
            print("1. Create a Numpy Array")
            print("2. Perform Mathematical Operations")
            print("3. Combine or Split Arrays")
            print("4. Search, Sort, or Filter Arrays")
            print("5. Compute Aggregates and Statistics")
            print("6. Exit")
            choice = input("Enter your choice: ")

            if choice == "1":
                self.create_array()

            elif choice == "2":
                self.math_operations()

            elif choice == "3":
                self.combine_or_split()

            elif choice == "4":
                self.search_sort_filter()

            elif choice == "5":
                self.aggregates_and_statistics()

            elif choice == "6":
                print("Thank you for using the NumPy Analyzer! Goodbye!")
                break

            else:
                print("Invalid choice! Try again.")

    def create_array(self):
        print("Select the type of array to create:")
        print("1. 1D Array")
        print("2. 2D Array")
        print("3. 3D Array")

        opt = input("Enter your choice: ")

        if opt == "1":
            n = int(input("Enter number of elements: "))
            elements = list(map(int, input("Enter elements separated by space: ").split()))
            self.array = np.array(elements)
            print("\nArray created successfully:")
            print(self.array)

        elif opt == "2":
            r = int(input("Enter number of rows: "))
            c = int(input("Enter number of columns: "))
            elements = list(map(int, input(f"Enter {r*c} elements separated by space: ").split()))
            self.array = np.array(elements).reshape(r, c)
            print("\nArray created successfully:")
            print(self.array)

        elif opt == "3":
            m = int(input("Enter number of matrices: "))
            r = int(input("Enter number of rows: "))
            c = int(input("Enter number of columns: "))
            total = m * r * c
            elements = list(map(int, input(f"Enter {total} elements separated by space: ").split()))
            self.array = np.array(elements).reshape(m, r, c)
            print("\nArray created successfully:")
            print(self.array)

        else:
            print("Invalid option!")
            return

        self.index_or_slice()

    def index_or_slice(self):
        if self.array is None:
            print("No array exists!")
            return

        while True:
            print("Choose an operation:")
            print("1. Indexing")
            print("2. Slicing")
            print("3. Back to Main Menu")

            ch = input("Enter your choice: ")

            if ch == "1":
                index = input("Enter index (e.g., 1 or 1,2 or 0,1,2): ")
                idx = tuple(map(int, index.split(",")))
                print("Element:", self.array[idx])

            elif ch == "2":
                print("Enter slicing format start:end (leave blank for full slice)")
                s = input("Enter slice (example 0:2 , or 1:4): ")
                dims = []

                for _ in range(self.array.ndim):
                    sl = input("Enter slice for next dimension (start:end): ")
                    a, b = sl.split(":")
                    dims.append(slice(int(a), int(b)))

                print("Sliced Array:")
                print(self.array[tuple(dims)])

            elif ch == "3":
                break
            else:
                print("Invalid option!")


    def math_operations(self):
        if self.array is None:
            print("No array available!")
            return

        print("Original Array:")
        print(self.array)

        size = self.array.size
        print("\nCreate another array of same size.")
        elements = list(map(int, input(f"Enter {size} elements: ").split()))
        second = np.array(elements).reshape(self.array.shape)

        while True:
            print("Choose operation:")
            print("1. Addition")
            print("2. Subtraction")
            print("3. Multiplication")
            print("4. Division")
            print("5. Back")

            op = input("Enter your choice: ")

            if op == "1":
                print(second + self.array)
            elif op == "2":
                print(self.array - second)
            elif op == "3":
                print(self.array * second)
            elif op == "4":
                print(self.array / second)
            elif op == "5":
                return
            else:
                print("Invalid option!")




    def combine_or_split(self):
        if self.array is None:
            print("No array exists!")
            return

        print("Original Array:")
        print(self.array)

        print("\nCreate another array of same shape to combine:")
        elements = list(map(int, input("Enter elements: ").split()))
        second = np.array(elements).reshape(self.array.shape)

        print("Choose operation:")
        print("1. Combine Arrays (concatenate)")
        print("2. Split Array")
        print("3. Back")


        ch = input("Enter choice: ")

        if ch == "1":
            print("Combined Array (Vertical Stack):")
            print(np.vstack((self.array, second)))

        elif ch == "2":
            print("Splitted Arrays:")
            parts = np.split(self.array, 2)
            for p in parts:
                print(p)

        elif ch == "3":
            return
        else:
            print("Invalid choice!")


    def search_sort_filter(self):
        if self.array is None:
            print("No array exists!")
            return
        
        print("Choose option:")
        print("1. Search a value")
        print("2. Sort array")
        print("3. Filter values")


        ch = input("Enter choice: ")

        if ch == "1":
            val = int(input("Enter value to search: "))
            print("Found at positions:")
            print(np.where(self.array == val))

        elif ch == "2":
            print("Sorted Array:")
            print(np.sort(self.array, axis=None).reshape(self.array.shape))

        elif ch == "3":
            cond = int(input("Show values greater than: "))
            print(self.array[self.array > cond])

        else:
            print("Invalid option!")

    def aggregates_and_statistics(self):
        if self.array is None:
            print("No array exists!")
            return
        
        print("Choose operation:")
        print("1. Sum")
        print("2. Mean")
        print("3. Median")
        print("4. Standard Deviation")
        print("5. Variance")
        print("6. Min & Max")
        print("7. Correlation (1D only)")

        ch = input("Enter choice: ")

        if ch == "1":
            print("Sum:", np.sum(self.array))
        elif ch == "2":
            print("Mean:", np.mean(self.array))
        elif ch == "3":
            print("Median:", np.median(self.array))
        elif ch == "4":
            print("STD:", np.std(self.array))
        elif ch == "5":
            print("Variance:", np.var(self.array))
        elif ch == "6":
            print("Min:", np.min(self.array))
            print("Max:", np.max(self.array))
        elif ch == "7":
            if self.array.ndim != 1:
                print("Correlation works only for 1D arrays!")
                return
            print("Correlation Table:")
            print(np.corrcoef(self.array))
        else:
            print("Invalid option!")


obj = DataAnalytics()
obj.main_menu()
