import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

# 1. Sample messy sales data
raw_data = {
    "Order_ID": list(range(101, 106)),
    "Customer": ["  arun kumar ", "PRIYA S", "PRIYA S", "karthik r", "divya m"],
    "Product": ["Laptop Stand", "Wireless Mouse", "Wireless Mouse", "USB-C Hub", "Webcam"],
    "Revenue": list((1500, 650, 650, 1800, 1200)),
    "Cost": list((900, 450, 450, 1350, 1400))
}

# 2. Clean & calculate Profit + Status
df = pd.DataFrame(raw_data).drop_duplicates(subset=["Order_ID"])
df["Customer"] = df["Customer"].str.strip().str.title()
df["Profit"] = df["Revenue"] - df["Cost"]
df["Status"] = df["Profit"].apply(lambda x: "Profit" if x >= 0 else "Loss")

# 3. Create Product Summary table
summary = df.groupby("Product")[["Revenue", "Cost", "Profit"]].sum().reset_index()

# 4. Export both tables to separate sheets in one Excel workbook
output_file = "Styled_Sales_Report.xlsx"
with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
    df.to_excel(writer, sheet_name="Cleaned_Orders", index=False)
    summary.to_excel(writer, sheet_name="Product_Summary", index=False)

# 5. Apply professional Excel styling (Navy Headers, White Bold Text, Auto-Width)
wb = load_workbook(output_file)
header_fill = PatternFill(start_color="1F4E78", end_color="1F4E78", fill_type="solid")
header_font = Font(color="FFFFFF", bold=True, size=11)

for sheet_name in wb.sheetnames:
    ws = wb[sheet_name]
    for cell in ws[1]:
        cell.fill = header_fill
        cell.font = header_font
        cell.alignment = Alignment(horizontal="center")

    for col in ws.columns:
        max_len = max(len(str(cell.value or "")) for cell in col)
        ws.column_dimensions[col[0].column_letter].width = max_len + 4

wb.save(output_file)
print("Success! Created multi-sheet styled Excel file:", output_file)
