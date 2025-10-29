"""
ABC Ltd Hotel Booking Data Analysis - Data Transformation

This script performs data transformation operations on aggregated booking data,
specifically calculating occupancy percentage as a key performance indicator.

Transformations performed:
- Creating derived columns (occupancy percentage)
- Converting decimal ratios to percentage format
- Rounding values for readability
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


# Preview aggregated bookings data structure
df_agg_bookings.head()


# Calculate occupancy percentage as a key performance metric
# Formula: Occupancy % = (Successful Bookings / Total Capacity) × 100
# This metric indicates how well hotel rooms are being utilized
df_agg_bookings['occ_pct'] = df_agg_bookings['successful_bookings'] / df_agg_bookings['capacity']
df_agg_bookings.head()


# Convert occupancy to percentage format and round to 2 decimal places
# Transforms decimal values (e.g., 0.75) to percentage format (e.g., 75.00)
df_agg_bookings['occ_pct'] = df_agg_bookings['occ_pct'].apply(lambda x: round(x * 100, 2))
df_agg_bookings.head()
