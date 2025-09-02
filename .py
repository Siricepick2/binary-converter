def biggest_bit(number):
    bit_value = 1
    digit = 0
    while 2 * bit_value <= number:
        bit_value = 2 * bit_value
        digit = digit + 1
    return [digit, bit_value]

# Convert decimal to binary
def decimal_to_binary(number):
    if number == 0:
        return "0"
    
    binary_str = ""
    remaining_number = number
    big_bit = biggest_bit(remaining_number)
    
    while remaining_number > 0:
        # subtract the biggest bit value
        remaining_number = remaining_number - big_bit[1]
        binary_str += "1"
        next_bit = biggest_bit(remaining_number)
        
        # fill with zeroes if gap in digits
        while big_bit[0] > next_bit[0] + 1:
            binary_str += "0"
            big_bit[0] -= 1
        
        big_bit = next_bit
    
    # fill trailing zeros if needed
    while big_bit[0] > 0:
        binary_str += "0"
        big_bit[0] -= 1

    return binary_str

# Convert binary to decimal
def binary_to_decimal(binary_str):
    decimal_value = 0
    for digit in binary_str:
        decimal_value = decimal_value * 2 + int(digit)
    return decimal_value

# --- Example Usage ---
number = int(input("Enter a decimal number: "))
binary_version = decimal_to_binary(number)
print(f"Decimal {number} -> Binary {binary_version}")

binary_input = input("Enter a binary number: ")
decimal_version = binary_to_decimal(binary_input)
print(f"Binary {binary_input} -> Decimal {decimal_version}")
