def main():
    n = int(input("Enter the number to be divided: "))
    b = int(input("Enter the divisor: "))
    
    j = n // b
    remainder = n % b
    
    if remainder == 0:
        return f"{j}.0"
        
    seen_remainders = {}
    decimal_digits = []
    
    # Simulate long division
    while remainder != 0:
        if remainder in seen_remainders:
            # Found the loop! Split into non-repeating and repeating parts
            repeat_start_index = seen_remainders[remainder]
            
            non_recurring = "".join(decimal_digits[:repeat_start_index])
            recurring = "".join(decimal_digits[repeat_start_index:])
            
            return f"{j}.{non_recurring}({recurring})"
            
        # Record the index where this remainder appeared
        seen_remainders[remainder] = len(decimal_digits)
        
        remainder *= 10
        decimal_digits.append(str(remainder // b))
        remainder %= b

    # If the decimal terminates (like 1/4 = 0.25)
    return f"{j}.{''.join(decimal_digits)}"

if __name__ == "__main__":    
    print("Result:", main())