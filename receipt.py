# Store raw item and tax values as strings (simulating form or file input)
item1_name = "Notebook"
item1_price = "4.99"
item1_qty = "2"

item2_name = "Pen Pack"
item2_price = "7.50"
item2_qty = "1"

item3_name = "Backpack"
item3_price = "34.99"
item3_qty = "1"

tax_rate = "0.075"  # 7.5% sales tax

# Convert string prices and tax rate to float for decimal math, and quantities to int for whole counts
price1 = float(item1_price)
qty1 = int(item1_qty)

price2 = float(item2_price)
qty2 = int(item2_qty)

price3 = float(item3_price)
qty3 = int(item3_qty)

tax_rate_num = float(tax_rate)

# Calculate line totals, subtotal, tax amount, and grand total
total1 = price1 * qty1
total2 = price2 * qty2
total3 = price3 * qty3

subtotal = total1 + total2 + total3
tax_amount = subtotal * tax_rate_num
grand_total = subtotal + tax_amount

# Print the formatted store receipt
print("=" * 40)
print("          STORE RECEIPT")
print("=" * 40)
print(f"{item1_name:<15} ${price1:.2f} x {qty1}   ${total1:>6.2f}")
print(f"{item2_name:<15} ${price2:.2f} x {qty2}   ${total2:>6.2f}")
print(f"{item3_name:<15} ${price3:.2f} x {qty3}  ${total3:>6.2f}")
print("-" * 40)
print(f"Subtotal:                     ${subtotal:>6.2f}")
print(f"Tax ({tax_rate_num * 100:.1f}%):                   ${tax_amount:>6.2f}")
print("=" * 40)
print(f"TOTAL:                        ${grand_total:>6.2f}")
print("=" * 40)
