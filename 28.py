def book_ticket(passenger, seat_class = "Economy", luggage_weight = 15):
    print(f"Passenger : {passenger} | class : {seat_class} | luggage :{luggage_weight} kg")
book_ticket("Karthik")
book_ticket("Puja", luggage_weight = 20, seat_class="Business")

def summarize_order(customer, *items, **options):
    print(f"\n Customer: {customer}")
    print("items (*args):", items)
    print("options (**kwargs):", options)
summarize_order("Anya", "Notebook", "pen", "Usb Drive", express = True, gift_wrap = False)
5
app_node = "Production"

def show_scope():
    app_node = "Testing"
    print("\n Inside function (local): ", app_node)

show_scope()
print("Oustside function (global): ", app_node)