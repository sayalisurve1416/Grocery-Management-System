
# Grocery Shop System - Test Cases

| ID | Scenario | Expected Result |
|---|---|---|
| TC01 | Add valid product | Product added |
| TC02 | Duplicate product code | Rejected |
| TC03 | Blank product code | Rejected |
| TC04 | Blank product name | Rejected |
| TC05 | Negative stock | Rejected |
| TC06 | Non-numeric stock | Rejected |
| TC07 | Display products | Products displayed |
| TC08 | Search valid code | Details displayed |
| TC09 | Search invalid code | Product not found |
| TC10 | Add valid order | Order added |
| TC11 | Unknown product order | Rejected |
| TC12 | Invalid order quantity | Rejected |
| TC13 | Add two orders | FIFO maintained |
| TC14 | Process oldest order | Oldest order processed |
| TC15 | Deduct stock | Stock reduced correctly |
| TC16 | Insufficient stock during processing | No deduction |
| TC17 | Empty queue | Clear message |
| TC18 | View pending orders | Oldest first |
| TC19 | View search history | Newest first |
| TC20 | Previous product | Previous product shown |
| TC21 | Back with insufficient history | Clear message |
| TC22 | Display linked list | Correct node sequence |
| TC23 | Display category tree | Correct hierarchy |
| TC24 | Performance test | Actual timings displayed |
| TC25 | Invalid menu option | Retry message |
| TC26 | Exit | Clean exit |

## Integration Test

1. Add Milk with stock 20.
2. Add Rice with stock 15.
3. Search both products.
4. Go back to Milk.
5. Add Milk order for 3 units.
6. Add Rice order for 2 units.
7. Process both orders.
8. Display products.

Expected stock:
Milk = 17
Rice = 13

