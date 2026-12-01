# Smart Sales — Python Sales & Invoice CLI System

A command-line sales checkout and customer receipt generator built in Python during my first year of the **BSc in Science of Computing** at **Dorset College Dublin**.

I'm sharing this project not just as a baseline exercise, but as an open learning lab. I'd love feedback from fellow developers and students on how to refactor the structure, handle edge cases better, and level up the code quality.

## What It Currently Does
- Captures customer name, product name, unit price (`€`), and quantity.
- Applies tiered discount rates based on subtotal thresholds (`5%`, `10%`, `15%`, or `0%`).
- Handles payment validation, change calculation, and loops (`while`) when the amount paid is below the total due.
- Prints a formatted receipt (`SMART SALES - CUSTOMER RECEIPT`) with order details, totals, and payment info.

## How to Run
Make sure Python 3 is installed, then run:

```bash
python sales_invoice_system.py
