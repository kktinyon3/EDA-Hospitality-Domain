"""
ABC Ltd Hotel Booking Data Analysis - Data Cleaning

This script performs data cleaning operations on hotel booking data including:
- Removing invalid guest counts
- Handling outliers in revenue data using statistical methods
- Validating revenue realized against room categories
- Checking for missing values
"""

import numpy as np
import pandas as pd

# Configure pandas display options for better data visibility
pd.set_option('display.max_columns', None)    # Show all columns
pd.set_option('display.max_columns', 20)      # Or set a specific number
pd.set_option('display.width', None)          # No width limit
pd.set_option('display.width', 1000)          # Or set specific width

# Load all dimension and fact tables for analysis
df_bookings     = pd.read_csv('fact_bookings.csv')
df_date         = pd.read_csv('dim_date.csv')
df_hotels       = pd.read_csv('dim_hotels.csv')
df_rooms        = pd.read_csv('dim_rooms.csv')
df_agg_bookings = pd.read_csv('fact_aggregated_bookings.csv')


# Generate statistical summary of booking data
df_bookings.describe()


# Identify bookings with invalid guest counts (zero or negative)
df_bookings[df_bookings.no_guests <= 0]


# Check current dataset size before cleaning
df_bookings.shape


# Remove invalid bookings with zero or negative guest counts
# Business rule: All valid bookings must have at least one guest
df_bookings = df_bookings[df_bookings.no_guests > 0]
df_bookings.shape


# Examine revenue range (per night) to identify potential anomalies
df_bookings.revenue_generated.min(), df_bookings.revenue_generated.max()


# Calculate statistical thresholds for outlier detection
# Using 3-sigma rule: data points beyond 3 standard deviations are outliers
avg, std = df_bookings.revenue_generated.mean(), df_bookings.revenue_generated.std()
avg, std


# Define acceptable revenue range using 3-sigma rule
higher_limit = avg + 3 * std
lower_limit = 0  # Setting to 0 instead of (avg - 3*std) as negative revenue is not sensible
print(lower_limit, ',', higher_limit)


# Check for bookings with zero or negative revenue (data quality issue)
df_bookings[df_bookings.revenue_generated <= 0]  # Result: 0 rows found


# Identify outlier bookings exceeding the upper revenue threshold
df_bookings[df_bookings.revenue_generated > higher_limit]


# Filter bookings within acceptable revenue range
df_bookings[df_bookings.revenue_generated < higher_limit]


# Remove revenue outliers from the dataset
df_bookings = df_bookings[df_bookings.revenue_generated < higher_limit]
df_bookings.shape


# Analyze revenue_realized column for potential outliers
df_bookings.revenue_realized.describe()


# Calculate upper threshold for revenue_realized using 3-sigma rule
higher_limit = df_bookings.revenue_realized.mean() + 3 * df_bookings.revenue_realized.std()
higher_limit


# Identify bookings with revenue_realized exceeding threshold
df_bookings[df_bookings.revenue_realized > higher_limit]


# Review room categories to understand revenue variations
df_rooms


# Investigate RT4 room category bookings (appeared as potential outliers)
df_bookings[df_bookings.room_category == "RT4"]


# Analyze revenue statistics specifically for RT4 room category
df_bookings[df_bookings.room_category == "RT4"].revenue_realized.describe()


# Calculate RT4-specific upper limit
print(23439 + 3 * 9048)


# Conclusion: No data cleaning required for revenue_realized
# The values that initially appeared as outliers are valid for RT4 room category
# RT4's mean + 3*SD (50,583) is higher than the suspected outlier values
# This indicates luxury room pricing naturally has higher variance


# HANDLING MISSING VALUES

# Identify all missing values in the dataset
df_bookings.isnull()


# Count missing values per column
df_bookings.isnull().sum()


# Data Quality Assessment:
# - Only 'ratings_given' column has missing values (77,897 missing ratings)
# - This is expected as not all guests provide ratings
# - No other columns contain missing values
# - No missing value removal needed; ratings are optional customer feedback
