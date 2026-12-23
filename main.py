def calculate_measurements():
    print("--- Standard Measurement & Statistics Calculator ---")
    # Sample dataset
    data = [15, 22, 34, 45, 22, 67, 89, 22, 45]
    
    # Basic Calculations
    total_sum = sum(data)
    count = len(data)
    mean = total_sum / count
    
    # Sorting for Median
    sorted_data = sorted(data)
    middle = count // 2
    if count % 2 == 0:
        # Even count: the median is the average of the two middle values
        median = (sorted_data[middle - 1] + sorted_data[middle]) / 2
    else:
        median = sorted_data[middle]

    print(f"Dataset: {data}")
    print(f"Total Sum: {total_sum}")
    print(f"Count of Items: {count}")
    print(f"Calculated Mean: {mean:.2f}")
    print(f"Calculated Median: {median}")

if __name__ == "__main__":
    calculate_measurements()
