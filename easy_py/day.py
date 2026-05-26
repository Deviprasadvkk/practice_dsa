def day_of_the_week(day, month, year):
    # Magic month transformation offset array
    t = [0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4]
    
    # Use a local variable for the calculation so we don't confuse tracking
    calc_year = year
    if month < 3:
        calc_year -= 1
        
    # Sakamoto's Congruence Equation
    day_index = (calc_year + calc_year//4 - calc_year//100 + calc_year//400 + t[month-1] + day) % 7
    
    days = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    return days[day_index]

# Test Drive
def main():
    day = int(input("Enter day: "))
    month = int(input("Enter month: "))
    year = int(input("Enter year: "))
    
    weekday = day_of_the_week(day, month, year)
    print(f"The day of the week for {day}/{month}/{year} is: {weekday}")

if __name__ == "__main__":
    main()

# Standalone test now returns the actual string name smoothly:
