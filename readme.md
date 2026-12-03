# Smart Electricity Bill Calculator (P5-Q01)

End-Term Practical Examination submission for **Python Application Programming (CSU1162 / CSU1162P)** at Shoolini University.

- **Student Name:** Anas Khan
- **Registration ID:** GF202563066
- **Group:** P5
- **Question Set:** P5-Q01

## Problem Overview
This program automates monthly electricity billing for a housing society in Solan using slab-wise HPSEB tariffs. It validates manual meter readings so invalid entries (where the current reading is less than the previous reading) are caught and skipped without crashing the program.

### Billing Rules
- **1 – 100 units:** Rs. 3.50 / unit
- **101 – 200 units:** Rs. 5.00 / unit
- **201 – 400 units:** Rs. 6.50 / unit
- **Above 400 units:** Rs. 8.00 / unit
- **Fixed Charge:** Rs. 50.00
- **Electricity Duty:** 5% on the energy charge only (applied strictly when `units > 300`)

## Files in This Repository
- `GF202563066_P5-Q01.py` – Main Python program
- `GF202563066_P5-QB1.txt` – Answer to Follow-up Question B1
- `GF202563066_P5-QB2.txt` – Answer to Follow-up Question B2

## How to Run
Make sure Python 3 is installed, then run:

```bash
python GF202563066_P5-Q01.py
```

## Output
```text
Invalid reading for H106 - current reading is less than previous reading

House	Units	Bill
H101	85	347.50
H102	190	850.00
H103	345	1932.12
H104	256	1264.00
H105	440	2643.50

Houses with >200 units: {'H103', 'H104', 'H105'}
Highest bill house: H105 (2643.50)
Average bill: 1407.42
Bill for 300 units: 1550.00
```
