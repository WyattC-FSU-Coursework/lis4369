import csv
import statistics


def get_requirements():
    print("Python Simple ***WINE*** Statistics! :)")
    print("\nProgram Requirements:\n"
          + "1. Create wine stats subdirectory with two files: main.py and functions.py.\n"
          + "2. Read \"wine-data.csv\" file.\n"
          + "3. Create user-defined get_range() function.\n"
          + "4. Use Python intrinsic (built-in) functions from \"statistics\" module.\n"
          + "5. Backward-engineer below results.")


def get_range(my_list):
    """
    Usage: Calculates range of wine point scores (difference between min and max)
    Parameters: my_list (use wine-data.csv)
    Returns: Range of wine point scores
    """
    return max(my_list) - min(my_list)


def get_stats_wine():
    """
    Usage: Simple Statistics: Dispersion, Central Tendency, and Variance
        1. call get_range() # returns range of wine point scores (difference between min and max)
        2. Except for get_range(), remaining stats come from statistics module
    Parameters: none
    Returns: none
    """
    help(get_stats_wine)

    # read wine point scores from csv file
    points = []
    with open("wine-data.csv", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            points.append(float(row["points"]))

    # data dispersion
    print("Data Dispersion (how data values are spread out):")
    print("number of observations: ", f"{len(points):,}")
    print("sum: ", f"{sum(points):,.2f}")
    print("min: ", f"{min(points):,.2f}")
    print("max: ", f"{max(points):,.2f}")
    print()

    help(get_range)

    # range, central tendency, and variance
    print("range: ", f"{get_range(points):,.2f}")
    print("mean: ", f"{statistics.mean(points):,.2f}")
    print("median: ", f"{statistics.median(points):,.2f}")
    print("mode: ", f"{statistics.mode(points):,.2f}")
    print("variance: ", f"{statistics.variance(points):,.2f}")
    print("standard deviation: ", f"{statistics.stdev(points):,.2f}")