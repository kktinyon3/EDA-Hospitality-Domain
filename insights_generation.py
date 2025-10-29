"""
ABC Ltd Hotel Booking Data Analysis - Insights Generation

This script generates key business insights from hotel booking data by answering
critical business questions:
1. Average occupancy rate by room category
2. Occupancy rate comparison across cities
3. Weekday vs weekend occupancy analysis
4. City-wise occupancy for specific months (June)
5. Revenue analysis by city
6. Month-by-month revenue trends

The script demonstrates data merging, grouping, aggregation, and handling
date format inconsistencies across different data sources.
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


# =============================================================================
# INSIGHT 1: AVERAGE OCCUPANCY RATE BY ROOM CATEGORY
# =============================================================================

# Calculate occupancy percentage for all bookings
# Formula: (Successful Bookings / Capacity) × 100
df_agg_bookings['occ_pct'] = 100 * df_agg_bookings['successful_bookings'] / df_agg_bookings['capacity']


# Preview the calculated occupancy percentage
df_agg_bookings.head(2)


# Explore groupby functionality - iterating through groups
# This demonstrates how groupby creates separate groups for analysis
df_agg_bookings.groupby('room_category')
for key, data in df_agg_bookings.groupby('room_category'):
    print("key: ", key)
    print("\n")
    print("data: ", data.occ_pct.mean())


# Calculate average occupancy by room category (RT1, RT2, RT3, RT4)
df_agg_bookings.groupby('room_category')['occ_pct'].mean().round(2)


# Review room dimension table for additional room attributes
df_rooms


# Merge aggregated bookings with room details to get room class information
# This enriches the data with room classifications (Standard, Elite, Premium, Presidential)
df = pd.merge(df_agg_bookings, df_rooms, left_on='room_category', right_on='room_id')
df.head()


# Calculate average occupancy by room class (broader categorization)
df.groupby('room_class')['occ_pct'].mean().round(2)


# Remove redundant room_id column after merge
# axis=1 indicates column operation; inplace=True modifies the dataframe directly
df.drop('room_id', axis=1, inplace=True)
df.head()


# =============================================================================
# INSIGHT 2: OCCUPANCY RATE BY CITY
# =============================================================================

# Preview hotel dimension table containing city information
df_hotels.head(3)


# Merge with hotel data to add city information to occupancy data
# Using inner join (default) to keep only matching records
df = pd.merge(df, df_hotels, on='property_id')
df.head()


# Calculate average occupancy rate for each city
df.groupby("city")["occ_pct"].mean()


# Visualize city-wise occupancy comparison using bar chart
df.groupby("city")["occ_pct"].mean().plot(kind='bar')


# =============================================================================
# INSIGHT 3: WEEKDAY VS WEEKEND OCCUPANCY COMPARISON
# =============================================================================

# Preview current dataframe structure
df.head(3)


# Preview date dimension table containing day_type (weekday/weekend) information
df_date.head()


# Merge with date dimension to add weekday/weekend classification
df = pd.merge(df, df_date, left_on="check_in_date", right_on="date")
df.head()


# Compare average occupancy between weekdays and weekends
# This insight helps optimize pricing and marketing strategies
df.groupby('day_type')['occ_pct'].mean().round(2)


# =============================================================================
# INSIGHT 4: JUNE OCCUPANCY BY CITY
# =============================================================================

# Check available months in the dataset
df["mmm yy"].unique()


# Filter data for June 2022 only
df_jun_22 = df[df['mmm yy'] == 'Jun 22']
df_jun_22


# Calculate and rank cities by occupancy in June
# Sorted in descending order to identify best-performing cities
df_jun_22.groupby('city')['occ_pct'].mean().round(2).sort_values(ascending=False)


# Load new August data for trend analysis
df_august = pd.read_csv('new_data_august.csv')
df_august.head()


# Verify column consistency between datasets
df_august.columns


df.columns


# Check dataset sizes
df_august.shape


df.shape


# Identify columns present in main dataset but missing in August data
set(df.columns) - set(df_august.columns)


# Identify columns present in August data but missing in main dataset
set(df_august.columns) - set(df.columns)


# Concatenate both datasets vertically to create comprehensive dataset
# ignore_index=True creates new sequential index; axis=0 indicates row-wise concatenation
latest_df = pd.concat([df, df_august], ignore_index=True, axis=0)


# Verify successful concatenation by viewing latest records
latest_df.tail()


# Confirm combined dataset size
latest_df.shape


# =============================================================================
# INSIGHT 5: REVENUE REALIZED BY CITY
# =============================================================================

# Preview bookings fact table - contains revenue but lacks city information
df_bookings.head(3)


# Preview hotels dimension table - contains city information
df_hotels.head(3)


# Merge bookings with hotel data to add city information for revenue analysis
df_bookings = pd.merge(df_bookings, df_hotels, on="property_id")
df_bookings.head(3)


# Calculate total revenue realized for each city
# Critical metric for identifying most profitable markets
df_bookings.groupby('city_x')['revenue_realized'].sum()


# =============================================================================
# INSIGHT 6: MONTH-BY-MONTH REVENUE TREND
# =============================================================================

# Preview bookings data with check-in dates
df_bookings.head(3)


# Preview date dimension structure
df_date.head(3)


# Check available month-year combinations in date dimension
df_date['mmm yy'].unique()


# Attempt to merge bookings with date dimension
# NOTE: This merge will fail due to date format inconsistencies between datasets
# The check_in_date and date columns have different formats/data types
# pd.merge(df_bookings, df_date, left_on="check_in_date", right_on="date")


# Check data types to identify format mismatch issue
# df_bookings_all.info()


# Check date dimension data types
df_date.info()


# DATE FORMAT CONVERSION PROCESS
# Converting date columns to datetime objects for proper merging


# Convert date column in date dimension to datetime format
# errors='coerce' handles invalid dates by converting them to NaT (Not a Time)
df_date['date'] = pd.to_datetime(df_date['date'], errors='coerce')
df_date.head()


# Verify successful datetime conversion
df_date.info()


# Convert check_in_date in bookings to datetime format
# format='mixed' handles multiple date formats in the same column
# dayfirst=True interprets dates like 13-05-22 as day-month-year
# errors='coerce' converts unparseable dates to NaT
df_bookings['check_in_date'] = pd.to_datetime(
    df_bookings['check_in_date'], 
    format='mixed',
    dayfirst=True,
    errors='coerce'
)


# Verify converted bookings data
df_bookings.head()


# Confirm datetime conversion in bookings dataset
df_bookings.info()


# Attempt merge again after datetime conversion
# NOTE: May still have issues if datetime objects have different precisions or timezones
# pd.merge(df_bookings, df_date, left_on="check_in_date", right_on="date")


# WORKAROUND: Convert datetime objects to standardized string format for reliable merging
# This ensures exact matching by using consistent YYYY-MM-DD format
df_date['date_str'] = df_date['date'].dt.strftime('%Y-%m-%d')
df_bookings['check_in_date_str'] = df_bookings['check_in_date'].dt.strftime('%Y-%m-%d')

# Merge using standardized string dates
# how='left' keeps all booking records even if no matching date found
merged_df = df_bookings.merge(df_date, left_on='check_in_date_str', right_on='date_str', how='left')


# Verify successful merge
merged_df.head()


# Calculate total revenue by month
# This reveals seasonal patterns and growth trends over time
merged_df.groupby("mmm yy")['revenue_realized'].sum()
