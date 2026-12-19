# Name: Ankit Kumar
# ERP: RU-25-10211
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

from pathlib import Path
import pandas as pd

FOLDER = Path(__file__).resolve().parent


def main():
    records = []
    regions = ('North', 'South', 'East')
    products = (('Stationery', 'Notebook'), ('Electronics', 'USB Cable'),
                ('Stationery', 'Pen'), ('Home', 'Water Bottle'))
    for index in range(15):
        category, product = products[index % len(products)]
        records.append({
            'Order_ID': f'ORD-{index + 1:03d}',
            'Date': f'2026-12-{index + 1:02d}',
            'Region': None if index == 4 else regions[index % len(regions)],
            'Category': category,
            'Product': product,
            'Units_Sold': None if index == 7 else index % 7 + 1,
            'Unit_Price': None if index == 10 else 50 + (index % 4) * 25,
        })
    raw = pd.DataFrame(records + [records[0].copy(), records[8].copy()])
    raw.to_csv(FOLDER / 'sales_raw.csv', index=False)
    clean = raw.drop_duplicates().copy().reset_index(drop=True)
    for column in ['Units_Sold', 'Unit_Price']:
        clean[column] = clean[column].fillna(clean[column].median())
    for column in ['Region', 'Category', 'Product']:
        clean[column] = clean[column].fillna(clean[column].mode().iloc[0])
    units = clean['Units_Sold']
    prices = clean['Unit_Price']
    # Reversing price order shows that multiply aligns Series by index label.
    clean['Total_Sales'] = units.multiply(prices.sort_index(ascending=False))
    clean.to_csv(FOLDER / 'sales_cleaned.csv', index=False)
    summary = clean.groupby(['Region', 'Category'])['Total_Sales'].agg(['sum', 'mean', 'count'])
    summary.to_csv(FOLDER / 'sales_grouped_summary.csv')
    report = (
        f'Raw rows: {len(raw)}\nClean rows: {len(clean)}\n'
        + '\nSouth region (loc):\n' + clean.loc[clean['Region'] == 'South', ['Order_ID', 'Total_Sales']].to_string(index=False)
        + '\n\nFirst three rows and four columns (iloc):\n' + clean.iloc[:3, :4].to_string(index=False)
        + '\n\nGroup totals, averages and counts:\n' + summary.to_string()
        + '\n\nDescriptive statistics:\n' + clean.describe().to_string() + '\n'
    )
    (FOLDER / 'sales_report.txt').write_text(report, encoding='utf-8')
    print(report)


if __name__ == '__main__':
    main()
