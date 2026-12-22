# Shipping spec

- Standard shipping is 5.00.
- Orders with subtotal **strictly greater than** 50.00 ship free (standard only).
- Express shipping is 15.00 and is never free.
- Subtotal must be >= 0; a negative subtotal raises ValueError.
- Return values are rounded to 2 decimals.
