def wind_chill(temp_fahrenheit, wind_speed):
    # Formula for wind chill
    return 35.74 + 0.6215 * temp_fahrenheit - 35.75 * (wind_speed ** 0.16) + 0.4275 * temp_fahrenheit * (wind_speed ** 0.16)

def celsius_to_fahrenheit(celsius):
    # Formula to convert Celsius to Fahrenheit
    return (celsius * 9/5) + 32

def main():
    # Get temperature from user
    temp = float(input("What is the temperature? "))
    scale = input("Fahrenheit or Celsius (F/C)? ").strip().upper()

    # Convert Celsius to Fahrenheit if necessary
    if scale == 'C':
        temp = celsius_to_fahrenheit(temp)

    # Loop through wind speeds from 5 to 60 mph, incrementing by 5
    for wind_speed in range(5, 65, 5):
        wind_chill_value = wind_chill(temp, wind_speed)
        # Display the result with two decimals of precision
        print(f"At temperature {temp:.1f}F, and wind speed {wind_speed} mph, the windchill is: {wind_chill_value:.2f}F")

if __name__ == "__main__":
    main()