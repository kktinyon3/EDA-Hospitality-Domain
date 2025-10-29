"""
ABC Ltd Hotel Booking Data Analysis - Data Exploration

This script performs initial exploratory data analysis on hotel booking data
to understand booking patterns, platform distribution, and hotel characteristics.
"""

import pandas as pd

print("Hotel Booking Data - Exploratory Data Analysis (EDA)")
print("Analyzing booking trends, revenue patterns, and platform performance")


# Load main booking transactions dataset
# Contains individual booking records with revenue, platform, and room category information
df_bookings = pd.read_csv('fact_bookings.csv')
df_bookings.head(4)


# Examine dataset dimensions
# Returns (number of rows, number of columns)
df_bookings.shape


# Identify all room categories available in the dataset
df_bookings['room_category'].unique()


# Identify all booking platforms/channels used by customers
df_bookings['booking_platform'].unique()


# Analyze booking distribution across different platforms
# Provides count of bookings for each platform (website, third-party aggregators, offline)
df_bookings.booking_platform.value_counts()


# Visualize booking platform distribution - line chart
# Note: Line chart may not be ideal for categorical data
df_bookings.booking_platform.value_counts().plot()


# Visualize booking platform distribution - vertical bar chart
# Better visualization for comparing categorical data
df_bookings.booking_platform.value_counts().plot(kind="bar")


# Visualize booking platform distribution - horizontal bar chart
# Alternative view for easier label reading
df_bookings.booking_platform.value_counts().plot(kind="barh")


# Generate statistical summary of numerical columns
# Includes count, mean, std, min, max, and quartiles
df_bookings.describe()


# Examine revenue range across all bookings
# Returns minimum and maximum revenue generated per booking
df_bookings.revenue_generated.min(), df_bookings.revenue_generated.max()


# Load supporting dimension and fact tables for comprehensive analysis
df_date         = pd.read_csv('dim_date.csv')                  # Date dimension with calendar attributes
df_hotels       = pd.read_csv('dim_hotels.csv')                # Hotel master data (properties, locations, categories)
df_rooms        = pd.read_csv('dim_rooms.csv')                 # Room type definitions
df_agg_bookings = pd.read_csv('fact_aggregated_bookings.csv')  # Pre-aggregated booking metrics


# Examine hotel dimension table size
df_hotels.shape


# Preview hotel master data
# Contains property details like city, category (Luxury/Business)
df_hotels.head(4)


# Analyze distribution of hotels by category (Luxury vs Business)
df_hotels.category.value_counts()


# Analyze hotel distribution across cities
# Identifies which cities have ABC Ltd properties
df_hotels.city.value_counts()


# Sort city distribution in ascending order
# Helps identify cities with fewer properties
df_hotels.city.value_counts().sort_values()


# Visualize hotel distribution by city - bar chart
# Shows comparative presence across different markets
df_hotels.city.value_counts().sort_values().plot(kind="bar")
