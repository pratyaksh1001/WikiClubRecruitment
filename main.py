def process_stock(product_list)-> tuple[int, list[str]]:
    total_value = 0
    out_of_stock_items = []

    for product in product_list:
        # Calculate the value of each product in stock
        try:
            stock_value = product[1] * product[2]
        except Exception as e:
            stock_value = 0

        total_value += stock_value # we have to add the stock value to total

        # Check for out of stock items
        if stock_value != 0: # have to check if value of stock is 0 or not
            out_of_stock_items.append(product[0]) # add is not the correct function, hence put append in place of add

    return total_value, out_of_stock_items
