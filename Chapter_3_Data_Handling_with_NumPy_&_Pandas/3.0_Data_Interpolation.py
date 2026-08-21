"""
Data Interpolation in Pandas
Data interpolation is a technique used to estimate missing values in a dataset based on existing data points.

Types of Interpolation:
1. Linear Interpolation: Estimates missing values by connecting two known data points with a straight line
2. Polynomial Interpolation: Uses polynomial functions to estimate missing values based on surrounding data points.
3. Spline Interpolation: Uses piecewise polynomial functions to estimate missing values, providing a smoother curve than linear interpolation.
4. Time-based Interpolation: Specifically designed for time series data, where missing values are estimated based on the temporal relationship between data points.
"""

import pandas as pd

#Values : 1000, 2000, 3000, 4000, 5000, 6000, 7000, 8000, 9000, 10000

data = {
    "Year": [2010, 2011, 2012, 2013, 2014, 2015, 2016, 2017, 2018, 2019],
    "Revenue": [1000, None, 3000, None, 5000, None, 7000, None, 9000, None]
}

df = pd.Series(data['Revenue'], index=data['Year'])
print("Original Series:")
print(df)

#After Appying the linear interpolation method to fill the missing values in the series
df_interpolated = df.interpolate(method='linear')
print("\nInterpolated Series:")
print(df_interpolated)

