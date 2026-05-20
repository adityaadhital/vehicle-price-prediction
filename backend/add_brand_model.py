import pandas as pd
import re
import sys

def extract_brand_model(title, description):
    brands = ['Toyota', 'Honda', 'Suzuki', 'Hyundai', 'Ford', 'BMW', 'Audi', 'Nissan', 'Kia', 'Mazda']
    combined_text = f"{title} {description}".lower() if pd.notna(title) and pd.notna(description) else ''
    found_brand = None
    found_model = None
    for brand in brands:
        if brand.lower() in combined_text:
            found_brand = brand
            break
    if found_brand and pd.notna(title):
        pattern = re.compile(re.escape(found_brand.lower()) + r'\s+([\w\-]+)', re.IGNORECASE)
        match = pattern.search(title.lower())
        if match:
            found_model = match.group(1)
    if not found_brand:
        found_brand = 'Unknown'
    if not found_model:
        found_model = 'Unknown'
    return found_brand, found_model

def main():
    filename = 'hamrobazar_cars_with_brand_model.csv'
    try:
        df = pd.read_csv(filename)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        sys.exit(1)
    except Exception as e:
        print(f"Error loading CSV: {e}")
        sys.exit(1)

    print("Columns found in CSV:", df.columns.tolist())

    try:
        title_col = next(col for col in df.columns if col.lower() == 'title')
        desc_col = next(col for col in df.columns if col.lower() == 'description')
    except StopIteration:
        print("ERROR: 'Title' and/or 'Description' columns not found in your CSV.")
        sys.exit(1)

    df[['Brand', 'Model']] = df.apply(
        lambda row: pd.Series(extract_brand_model(row[title_col], row[desc_col])),
        axis=1
    )

    # Remove Lot No if it exists
    if 'Lot No' in df.columns:
        df = df.drop(columns=['Lot No'])

    output_file = 'hamrobazar_cars_with_brand_model_no_lotno.csv'
    df.to_csv(output_file, index=False, encoding='utf-8')
    print(f"Done! Saved updated CSV as {output_file}")

if __name__ == "__main__":
    main()