# cars_sales-_analysis

Data cleaning and outlier analysis of a used cars sales dataset with pandas, with missing values handling and a comparison of the price distribution before and after a log transform.

## Steps

1. Input data: read the raw file cars_sale_v3.csv.
2. Cleaning columns: fix the column names, strip the text columns and unify the writing of brands, models and cities.
3. Types: convert price, mileage, year and sale date to the right types.
4. Missing values: fill the price with the median of the same model and year, and the mileage with the median of the same year.
5. Duplicates: check the duplicated car ids.
6. Outliers: calculate the IQR bounds for the price.
7. Log transform: apply log on the price and compare the bounds before and after.
8. Charts: boxplot for the price before and after the log, saved as a png.
9. Output: save the cleaned data as an Excel file.

## Files

- cars_sale_v3.csv - raw data
- project_cars_sale.py - the script
- cars_sale_cleaned.xlsx - cleaned data (output)
- price_before_after.png - the chart (output)

## Tools

Python, pandas, numpy, matplotlib

## How to run

pip install pandas numpy matplotlib openpyxl

python project_cars_sale.py
