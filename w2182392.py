"""
Air Traffic Analyzer
====================

Analyses a 12-hour window of airport departure data loaded from a CSV file
(e.g. LHR2025.csv), prints summary statistics, appends them to results.txt and
draws a histogram of hourly departures for a chosen airline using graphics.py.

Run with:  python w2182392.py
"""
from graphics import *
import csv
import os

data_list = []   # data_list An empty list to load and hold data from csv file

def load_csv(CSV_chosen):
    """Load the rows of the given CSV file (skipping the header) into data_list."""
    with open(CSV_chosen, 'r', encoding='utf-8') as file:
        csvreader = csv.reader(file)
        next(csvreader)  # skip header row
        for row in csvreader:
            data_list.append(row)



AIRPORT_CODES = {
    "LHR": "London Heathrow", "MAD": "Madrid Adolfo Suárez-Barajas", 
    "CDG": "Charles De Gaulle International", "IST": "Istanbul Airport International",
    "AMS": "Amsterdam Schiphol", "LIS": "Lisbon Portela", "FRA": "Frankfurt Main", 
    "FCO": "Rome Fiumicino", "MUC": "Munich International", "BCN": "Barcelona International"
}

AIRLINE_CODES = {
    "BA": "British Airways", "AF": "Air France", "AY": "Finnair",
    "KL": "KLM", "SK": "Scandinavian Airlines", "TP": "TAP Air Portugal",
    "TK": "Turkish Airlines", "W6": "Wizz Air", "U2": "easyJet",
    "FR": "Ryanair", "A3": "Aegean Airlines", "SN": "Brussels Airlines",
    "EK": "Emirates", "OR": "Qatar Airways", "IB": "Iberia",
    "LH": "Lufthansa"
}



def validate_code(valid_code_dict):
    while True:
        code = input("Please enter a three-letter city code:").upper()

        if len(code)!= 3:   #length check
            print("Wrong code length - please enter a three-letter city code")
            continue
        
        if code not in valid_code_dict:  #availability check
            print("Unavailable city code - please enter a valid city code")
            continue
        
        return code, valid_code_dict[code]
    

def validate_year():
    while True: 
        try: #Data Type Check
            year_input = input("Please enter the year required in the format YYYY: ")
            year = int(year_input)
            if len(year_input) != 4:
                raise ValueError
            
        except ValueError:
            print("Wrong data type - please enter a four-digit year value")
            continue

        #Range Check
        if year < 2000 or year > 2025:
            print("Out of range - please enter a value from 2000 to 2025")
            continue
            
        return str(year)


def t2_flights(): 
    count = 0
    # Counting Terminal 2 flights n[8] is the terminal column
    for n in data_list: 
        if str(n[8])== '2':
            count = count+1
    return count

def distance_under600():
    count = 0
    # Counting flights under 600 miles n[5] is the distance column
    for n in data_list:
        if int(n[5])< 600:
            count = count+1
    return count



def no_airfrance_flights():
    count = 0  
    for n in data_list:
        airline_code = n[1] 
        airline_name = airline_code[:2] 
        if airline_name == 'AF':
            count = count + 1
    return count

def temp_check():
    count = 0
    for n in data_list:
        # n[10] is the weather condition column and splitting to isolate temperature
        WeatherCondition = n[10].split('°') 
        temp = WeatherCondition[0]
        if int(temp) < 15:
            count = count+1
    return count

def no_british_flights():
    count = 0
    for n in data_list:
        airline_code = n[1]
        airline_name = airline_code[:2]
        if airline_name == 'BA':
            count = count +1
    avg = float(count)/12 # Average over 12 hours
    return round(avg, 2)
    
def percentage_british_flights():
    count = 0
    for n in data_list: 
        airline_code = n[1]
        airline_name = airline_code[:2]
        if airline_name == 'BA':
            count = count +1
    percentage = (count/len(data_list))*100
    return round(percentage, 2)


def airFrance_delayed():
    delayed_count = 0
    total_af_count = 0 
    
    for n in data_list:
        airline_code = n[1]
        airline_name = airline_code[:2]
        
        if airline_name == 'AF':
            total_af_count = total_af_count + 1
            if n[2] != n[3]:
                delayed_count = delayed_count + 1
                
    # Prevent crash if there are 0 Air France flights
    if total_af_count == 0:
        return 0.0
        
    percentage = (delayed_count / total_af_count) * 100
    return round(percentage, 2)

def rainfall_hours():
    rain_hours_set = set() # Set to hold unique hours with rain
    for n in data_list: 
        weather_condition = n[10].lower() 
        
        # Check if the word 'rain' is in the weather string
        if 'rain' in weather_condition:
            departure_hour = n[2][:2] 
            
            # Add the unique hour to the set
            rain_hours_set.add(departure_hour)

    return len(rain_hours_set)


def find_least_frequent():
    destinations = [] 
    counts = {} # Dictionary to hold destination code counts
    for item in data_list:
        destination_code = item[4] # Destination is at index 4
        counts[destination_code] = counts.get(destination_code, 0) + 1 
            
    least_frequent_codes = []
    
    # Ensure counts is not empty before proceeding
    if counts:
        # Find the minimum frequency after all counting is complete
        min_frequency = min(counts.values()) 
        
        # Iterate through the counts again to collect ALL codes 
        # that match the true minimum frequency
        for code, count in counts.items():
            if count == min_frequency:
                least_frequent_codes.append(code)

    # Map the collected codes back to their full airport names
    for code in least_frequent_codes:
        if code in AIRPORT_CODES:
            destinations.append(AIRPORT_CODES[code])
            
    return destinations 
    
def write_to_results_file(text_to_write):

    filename = "results.txt"
    try: # Open the file in append mode to stop overwriting
        with open(filename, 'a', encoding='utf-8') as f: 
            f.write(text_to_write + '\n')
    except Exception as e:
        print(f"Error writing to file {filename}: {e}")


def get_valid_airline_code(valid_codes_dict):
    
    while True:
        
        code = input("Enter a two-character Airline code to plot a histogram: ").upper()

        # check if the code is in valid codes dictionary
        if code not in valid_codes_dict:
            print("Unavailable Airline code please try again.") 
            continue
            
        # Return the code and its full name
        return code, valid_codes_dict[code]
    
def calculate_hourly_flights(data_list, target_airline_code):
    
    hourly_counts = {}
    
    # Initialize all 12 hours (00 to 11) to count 0
    for i in range(12):
        hourly_counts[str(i).zfill(2)] = 0  # Zfill for leading zero
                                           
    for row in data_list:
        flight_num = row[1]
        scheduled_dep = row[2] 
        airline_code = flight_num[:2]
        
        if airline_code == target_airline_code:
            # Extract the hour 
            hour = scheduled_dep[:2] 
            
            # Check if the hour is within the defined 12-hour period
            if hour in hourly_counts:
                hourly_counts[hour] += 1 # Increment count for that hour
                
    return hourly_counts


def draw_histogram(hourly_counts, airline_name, airport_name, year_str):
    

    WINDOW_WIDTH = 850
    WINDOW_HEIGHT = 600
    MARGIN = 70
    
    # Determine max bar length for dynamic scaling 
    max_flights = max(hourly_counts.values()) if hourly_counts else 1
    
    # Scaling factor 
    BAR_MAX_WIDTH = WINDOW_WIDTH - (MARGIN * 4) 
    SCALE_FACTOR = BAR_MAX_WIDTH / max_flights

    win = GraphWin("Histogram", WINDOW_WIDTH, WINDOW_HEIGHT)
    win.setBackground('#F1F3E0')  
    
    # Title  
    title_text = f"Departures by hour for {airline_name} from {airport_name} {year_str}"
    title = Text(Point(WINDOW_WIDTH / 2, MARGIN / 2), title_text)
    title.setSize(14)
    title.setStyle("bold")
    title.draw(win)

    # Y-Axis Label and position setup 
    Y_START = MARGIN * 2
    BAR_SPACING = (WINDOW_HEIGHT - Y_START - MARGIN) / 12 
    
    # Draw Y-Axis label 
    y_axis_label = Text(Point(MARGIN / 2, Y_START + 5 * BAR_SPACING), "Hours\n00:00\nto\n12:00")
    y_axis_label.draw(win)

    hours = sorted(hourly_counts.keys())
    
    # Draw Bars and Labels
    for i, hour_str in enumerate(hours):
        count = hourly_counts[hour_str]
        
        # Bar coordinates
        x1 = MARGIN * 2.5 
        y1 = Y_START + (i * BAR_SPACING) + 5
        x2 = x1 + (count * SCALE_FACTOR) # Scaled width 
        y2 = Y_START + ((i + 1) * BAR_SPACING) - 5
        
        # Draw Bar
        bar = Rectangle(Point(x1, y1), Point(x2, y2))
        bar.setFill('#313647')
        bar.setOutline('darkred')
        bar.draw(win)
        
        # Draw numerical count value 
        count_label = Text(Point(x2 + 20, (y1 + y2) / 2), str(count))
        count_label.setSize(10)
        count_label.draw(win)
        
        # Draw Y-axis hour label
        hour_point = Point(MARGIN * 1.5, (y1 + y2) / 2)
        hour_label = Text(hour_point, hour_str)
        hour_label.setSize(10)
        hour_label.draw(win)

    win.getMouse() # Keep window open until user clicks
    win.close()


def main_program():
    
    while True:
        airport_code, airport_name = validate_code(AIRPORT_CODES)
        year_str = validate_year()

        # Setting up the header 
        selected_data_file = airport_code + year_str + '.csv'
        if not os.path.exists(selected_data_file):
            print(f"No data file found for {airport_name} {year_str} ({selected_data_file}) - please try again")
            continue

        header1 = '****************************************************************************'
        header2 = f'{selected_data_file} selected - Planes departing {airport_name} {year_str}'
        header3 = '****************************************************************************'

        print(header1)
        write_to_results_file(header1)

        print(header2)
        write_to_results_file(header2)

        print(header3)
        write_to_results_file(header3)
        
        
        load_csv(selected_data_file)

        # 1. Total Flights
        line_1 = f"The total number of flights from this airport was {len(data_list)}"
        print(line_1)
        write_to_results_file(line_1)
        
        # 2. Terminal Two Flights
        line_2 = f"The total number of flights departing Terminal Two was {t2_flights()}"
        print(line_2)
        write_to_results_file(line_2)
        
        # 3. Distance under 600 miles
        line_3 = f"The total number of departures on flights under 600 miles was {distance_under600()}"
        print(line_3)
        write_to_results_file(line_3)

        # 4. Air France Total
        line_4 = f"There were {no_airfrance_flights()} Air France flights from this airport"
        print(line_4)
        write_to_results_file(line_4)

        # 5. Temp Check
        line_5 = f"There were {temp_check()} flights departing in temperatures below 15 degrees"
        print(line_5)
        write_to_results_file(line_5)

        # 6. Average BA Flights
        line_6 = f"There was an average of {no_british_flights()} British Airways flights per hour from this airport"
        print(line_6)
        write_to_results_file(line_6)

        # 7. Percentage BA Flights
        line_7 = f"British Airways planes made up {percentage_british_flights()}% of all departures"
        print(line_7)
        write_to_results_file(line_7)

        # 8. Air France Delayed Percentage
        line_8 = f"{airFrance_delayed()}% of Air France departures were delayed"
        print(line_8)
        write_to_results_file(line_8)

        # 9. Rainfall Hours
        line_9 = f"There were {rainfall_hours()} hours in which rain fell"
        print(line_9)
        write_to_results_file(line_9)

        # 10. Least Common Destination
        line_10 = f"The least common destinations are {find_least_frequent()}"
        print(line_10)
        write_to_results_file(line_10)

        write_to_results_file('\n')


        #drawing the Histogram
        
        # 1. Get and Validate Airline Code
        airline_code, airline_name = get_valid_airline_code(AIRLINE_CODES)
            
        # 2. Calculate data for histogram
        hourly_flights = calculate_hourly_flights(data_list, airline_code)
            
        # 3. Draw histogram
        draw_histogram(hourly_flights, airline_name, airport_name, year_str)

        while True:
            # Ask the user if they want to load a new data file? Y/N 
            continue_input = input("Do you want to select a new data file? Y/N: ").upper()
            
            if continue_input == 'N':
                print("Thank you. End of run")
                return # Exit the function and end the program
            elif continue_input == 'Y':
                data_list.clear()
                break # Break inner loop, continue outer while True loop (restart analysis)
            else:
                print("Invalid input. Please enter Y or N.")


if __name__ == "__main__":
    main_program()

