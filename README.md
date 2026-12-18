# Air Traffic Analyzer

A command-line Python program that analyses airport departure data from CSV files. It prints a set of summary statistics, saves them to `results.txt`, and draws a histogram of hourly departures for a chosen airline.

## Features

For the selected airport and year, the program reports:

- Total number of departing flights
- Flights departing from Terminal 2
- Flights under 600 miles
- Number of Air France flights
- Flights departing in temperatures below 15 °C
- Average British Airways flights per hour
- British Airways share of all departures (%)
- Percentage of Air France departures that were delayed
- Number of hours in which rain fell
- The least common destination(s)

It then asks for a two-letter airline code (e.g. `BA`, `AF`, `KL`) and draws a horizontal bar chart of that airline's departures for each hour from 00:00 to 12:00.

All input is validated: airport codes must be three letters and recognised, years must be four digits between 2000 and 2025, and airline codes must be known.

## Requirements

- Python 3.8 or later
- Tkinter (included with most Python installs; on Linux you may need `sudo apt install python3-tk`)
- [`graphics.py`](https://mcsp.wartburg.edu/zelle/python/) by John Zelle (included in this repository)

No third-party packages need to be installed.

## Usage

```bash
git clone https://github.com/<your-username>/air-traffic-analyzer.git
cd air-traffic-analyzer
python w2182392.py
```

Example session:

```
Please enter a three-letter city code:LHR
Please enter the year required in the format YYYY: 2025
****************************************************************************
LHR2025.csv selected - Planes departing London Heathrow 2025
****************************************************************************
The total number of flights from this airport was 490
The total number of flights departing Terminal Two was 106
...
Enter a two-character Airline code to plot a histogram: BA
```

A histogram window opens; click anywhere in it to close it. You can then load another data file or quit.

## Data

Data files are named `<AIRPORT CODE><YEAR>.csv` and sit in the same folder as the script. Included samples:

| File          | Airport                         | Year |
|---------------|---------------------------------|------|
| `LHR2025.csv` | London Heathrow                 | 2025 |
| `CDG2021.csv` | Charles de Gaulle International | 2021 |

Each file has a header row followed by one row per departure:

```
AirportCode,FlightNum,ScheduledDepature,ActualDeparture,Destination,Distance miles,ScheduledArrival,ActualArrival,DepartureTerminal,RunwayNum,WeatherConditions
LHR,FR236,00:00,00:00,AMS,230,01:20,01:20,5,2,18°C clear
```

To analyse another airport, add a CSV in this format with a matching filename (e.g. `AMS2024.csv`).

## Output

Each run appends its statistics to `results.txt` in the project folder. Git ignores this file.

## Project structure

```
.
├── w2182392.py     # Main program
├── graphics.py     # Zelle's graphics library (GPL)
├── LHR2025.csv     # Sample data
├── CDG2021.csv     # Sample data
└── README.md
```

## Credits

- `graphics.py` © John Zelle, released under the GPL. It is the companion library to *Python Programming: An Introduction to Computer Science*.
