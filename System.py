import customtkinter as ctk
import tkinter as tk
import json
from pathlib import Path
from tkinter import messagebox
from datetime import datetime


ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("dark-blue")
ctk.set_window_scaling(1.2)


class LoginApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Login Page")
        self.geometry("450x350")
        self.resizable(False, False)

        # Username
        self.label_username = ctk.CTkLabel(self, text="Username:")
        self.label_username.pack(pady=(30, 5))
        self.entry_username = ctk.CTkEntry(self, placeholder_text="Enter username")
        self.entry_username.pack(pady=5)

        # Password
        self.label_password = ctk.CTkLabel(self, text="Password:")
        self.label_password.pack(pady=5)
        self.entry_password = ctk.CTkEntry(
            self, placeholder_text="Enter password", show="*"
        )
        self.entry_password.pack(pady=5)

        # Password toggle
        self.show_password_var = tk.BooleanVar()
        self.show_password_toggle = ctk.CTkCheckBox(
            self,
            text="Show password",
            variable=self.show_password_var,
            command=self.toggle_password_visibility,
        )
        self.show_password_toggle.pack(pady=5)

        # Remember me
        self.remember_me = ctk.CTkCheckBox(self, text="Remember me")
        self.remember_me.pack(pady=5)

        # Login button
        self.login_button = ctk.CTkButton(self, text="Login", command=self.login)
        self.login_button.pack(pady=15)

        # Load users
        self.users = self.load_users()

    def toggle_password_visibility(self):
        self.entry_password.configure(show="" if self.show_password_var.get() else "*")

    def load_users(self):
        try:
            path = Path("extra") / "credentials.json"
            with open(path, "r") as f:
                data = json.load(f)
                return data.get("users", [])
        except FileNotFoundError:
            messagebox.showwarning(
                "User File Missing", "No users.json file found. Using default user."
            )
            return []
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load users: {e}")
            return []

    def login(self):
        username = self.entry_username.get()
        password = self.entry_password.get()

        for user in self.users:
            if user["username"] == username and user["password"] == password:
                messagebox.showinfo("Login Successful", f"Welcome, {username}!")
                self.open_main_window(username)
                return
        messagebox.showerror("Login Failed", "Invalid username or password")

    def open_main_window(self, username):
        # Hide the login window
        self.withdraw()

        # Create and show the billing window
        billing_window = Main_app(username, self)
        billing_window.mainloop()


class Main_app(ctk.CTk):
    def __init__(self, username, login_window):
        super().__init__()

        self.login_window = login_window
        self.username = username

        self.title("Restaurant Billing System")
        self.geometry("1200x800")

        font_t = ctk.CTkFont(family="Helvetica", size=18, weight="bold")
        self.font_t = font_t

        font_c = ctk.CTkFont(family="Helvetica", size=15, weight="normal")
        self.font_c = font_c

        f_g = ("white", "gray10")

        self.total_quantity = 0  # Initialize total_quantity to avoid attribute error

        # Top frame: 20% of height
        top_frame = ctk.CTkFrame(self)
        top_frame.place(relx=0, rely=0, relwidth=1, relheight=0.2)

        # Enhance customer details in top_frame
        # Clear existing widgets in top_frame
        for widget in top_frame.winfo_children():
            widget.destroy()

        # Add labels and entries for customer details and date/time
        font_t = self.font_t

        # Bottom frame: 80% of height
        bottom_frame = ctk.CTkFrame(self)
        bottom_frame.place(relx=0, rely=0.2, relwidth=1, relheight=0.8)

        # --- Divide top_frame into two columns (30%-70%) ---
        left_top = ctk.CTkFrame(top_frame, fg_color=f_g)
        left_top.place(relx=0, rely=0, relwidth=0.3, relheight=1)

        right_top = ctk.CTkFrame(top_frame)
        right_top.place(relx=0.3, rely=0, relwidth=0.7, relheight=1)

        # --- Divide bottom_frame into two columns (50%-50%) ---
        left_bottom = ctk.CTkFrame(bottom_frame, fg_color=f_g)
        left_bottom.place(relx=0, rely=0, relwidth=0.5, relheight=1)

        right_bottom = ctk.CTkFrame(bottom_frame)
        right_bottom.place(relx=0.5, rely=0, relwidth=0.5, relheight=1)

        # customer details top right

        customer_details = ctk.CTkFrame(right_top)
        customer_details.place(relx=0, rely=0, relwidth=1, relheight=1)

        left_upper_bottom = ctk.CTkFrame(left_bottom, fg_color=f_g)
        left_upper_bottom.place(relx=0, rely=0, relwidth=1, relheight=0.7)

        left_lower_bottom = ctk.CTkFrame(left_bottom, fg_color=f_g)
        left_lower_bottom.place(relx=0, rely=0.7, relwidth=1, relheight=0.3)
        ctk.CTkLabel(left_lower_bottom, text="Add Menu Items", font=font_t).pack(
            pady=10
        )

        #        self.create_menu_items(left_upper_bottom)

        top_right_bottom = ctk.CTkFrame(right_bottom)  # Optional color
        top_right_bottom.place(relx=0, rely=0, relwidth=1, relheight=0.5)

        bottom_right_bottom = ctk.CTkFrame(right_bottom)  # Optional color
        bottom_right_bottom.place(relx=0, rely=0.5, relwidth=1, relheight=0.5)

        ctk.CTkLabel(
            customer_details,
            text="Customer Details",
            font=ctk.CTkFont(size=20, weight="bold"),
        ).grid(row=0, column=0, columnspan=4, pady=5)

        ctk.CTkLabel(customer_details, text="Customer Name:").grid(
            row=1, column=0, padx=5, pady=5, sticky="e"
        )
        self.c_name_entry = ctk.CTkEntry(
            customer_details, placeholder_text="Enter Customer Name", font=font_t, width=300
        )
        self.c_name_entry.grid(row=1, column=1, padx=5, pady=5, sticky="w")

        ctk.CTkLabel(customer_details, text="Phone Number:").grid(
            row=2, column=0, padx=5, pady=5, sticky="e"
        )
        self.c_phone_entry = ctk.CTkEntry(
            customer_details, placeholder_text="Enter Phone Number", font=font_t, width=300
        )
        self.c_phone_entry.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        ctk.CTkLabel(customer_details, text="Date:", text_color="white").grid(
            row=1, column=4, padx=5, pady=5, sticky="e"
        )
        self.date_label = ctk.CTkLabel(customer_details, text="")
        self.date_label.grid(row=2, column=1, padx=5, pady=5, sticky="w")

        ctk.CTkLabel(customer_details, text="Date and Time:", text_color="white").grid(
            row=1, column=4, padx=5, pady=5, sticky="e"
        )
        self.time_label = ctk.CTkLabel(customer_details, text="")
        self.time_label.grid(row=1, column=5, padx=5, pady=5, sticky="w")
        self.update_time()

        # --buttons for mode selection
        ai_button = ctk.CTkButton(
            left_top,
            text="AI",
            font=("Arial", 14),
            command=self.AI_fun,
            height=100,
            width=100,
            fg_color="#06b6d4",
        )
        ai_button.grid(row=1, column=0, padx=30, pady=20, sticky="e")

        manual_button = ctk.CTkButton(
            left_top,
            text="Manual",
            font=("Arial", 14),
            command=lambda: print("You are there"),
            height=100,
            width=100,
            fg_color="#06b6d4",
        )
        manual_button.grid(row=1, column=1, padx=30, pady=20, sticky="w")

        # Menu Selection section

        with open("extra/menu.json", "r") as file:
            self.menu_items = json.load(file)

        self.selected_items = []
        self.checked_vars = {}
        self.Course = []

        # Fixed header for search and back button
        header_frame = ctk.CTkFrame(left_upper_bottom)
        header_frame.pack(fill="x", padx=20, pady=5)

        self.search_var = tk.StringVar()
        search_entry = ctk.CTkEntry(
            header_frame,
            textvariable=self.search_var,
            placeholder_text="Search Menu Items",
            font=font_t,
        )
        search_entry.grid(row=0, column=1, padx=10, pady=10, sticky="ew")
        ctk.CTkButton(header_frame, text="Search", command=lambda: Search()).grid(
            row=0, column=2, padx=10, pady=10, sticky="ew"
        )
        ctk.CTkButton(
            header_frame,
            text="⬅ Back to Courses",
            command=lambda: Course_selection("back"),
            fg_color="#34568B"
        ).grid(row=0, column=0, padx=10, pady=10, sticky="ew")

        # New fixed frame for course selection
        items_frame = ctk.CTkScrollableFrame(left_upper_bottom, width=400)
        items_frame.pack(pady=10, padx=20, fill="both", expand=True)

        ctk.CTkLabel(items_frame, text="Choose Course", font=font_t).grid(
            row=0, column=0, columnspan=5, padx=10, pady=10
        )
        ctk.CTkButton(
            items_frame,
            text="Main Course",
            command=lambda: Course_selection("Main Course"),
            font=font_t,
        ).grid(row=1, column=0, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(
            items_frame,
            text="Starters",
            command=lambda: Course_selection("Starters"),
            font=font_t,
        ).grid(row=1, column=1, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(
            items_frame,
            text="Breads",
            command=lambda: Course_selection("Breads"),
            font=font_t,
        ).grid(row=2, column=0, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(
            items_frame,
            text="Desserts",
            command=lambda: Course_selection("Desserts"),
            font=font_t,
        ).grid(row=2, column=1, padx=10, pady=5, sticky="ew")
        ctk.CTkButton(
            items_frame,
            text="Drinks",
            command=lambda: Course_selection("Drinks"),
            font=font_t,
        ).grid(row=2, column=2, padx=10, pady=5, sticky="ew")

        # Create a separate, scrollable frame for the dynamic course items

        # Function must be defined before use
        def Course_selection(course_name):
            self.search_var.set("")  # Clear search entry
            self.Course.clear()

            for widget in items_frame.winfo_children():
                if isinstance(widget, ctk.CTkFrame):
                    widget.destroy()

            ctk.CTkButton(
                items_frame,
                text="Main Course",
                command=lambda: Course_selection("Main Course"),
                font=font_c,
            ).grid(row=1, column=0, padx=10, pady=5, sticky="ew")
            ctk.CTkButton(
                items_frame,
                text="Starters",
                command=lambda: Course_selection("Starters"),
                font=font_c,
            ).grid(row=1, column=1, padx=10, pady=5, sticky="ew")
            ctk.CTkButton(
                items_frame,
                text="Breads",
                command=lambda: Course_selection("Breads"),
                font=font_c,
            ).grid(row=2, column=0, padx=10, pady=5, sticky="ew")
            ctk.CTkButton(
                items_frame,
                text="Desserts",
                command=lambda: Course_selection("Desserts"),
                font=font_c,
            ).grid(row=2, column=1, padx=10, pady=5, sticky="ew")
            ctk.CTkButton(
                items_frame,
                text="Drinks",
                command=lambda: Course_selection("Drinks"),
                font=font_c,
            ).grid(row=2, column=2, padx=10, pady=5, sticky="ew")

            if course_name == "back":
                # Clear items_frame but keep the header
                return
            else:
                for widget in items_frame.winfo_children():
                    if isinstance(widget, ctk.CTkButton):
                        widget.destroy()

                self.Course.append(course_name)
                row = 0
                # Loop through items for the selected course and add them to items_frame
                for i in self.menu_items[course_name]:
                    item_subframe = ctk.CTkFrame(items_frame, height=50, width=500, fg_color=f_g)
                    item_subframe.grid(
                        row=row, column=0, padx=10, pady=5, sticky="nsew"
                    )

                    c = i["item"]
                    price = int(i["price"])

                    ctk.CTkLabel(item_subframe, text=c, font=font_t).grid(
                        row=0, column=0, padx=10, pady=10, sticky="w"
                    )
                    ctk.CTkLabel(item_subframe, text=f"₹{price}", font=font_t).grid(
                        row=0, column=1, padx=10, pady=10, sticky="w"
                    )

                    spin = tk.Spinbox(item_subframe, from_=0, to=100, width=5)
                    spin.grid(row=0, column=2, padx=10, pady=10, sticky="w")

                    ctk.CTkButton(
                        item_subframe,
                        text="Add to Order",
                        font=font_t,
                        command=lambda item=i, price=price, quantity=spin: (
                            show_order(
                                item["item"],
                                price=price,
                                quantity=int(quantity.get()),
                                Total=price * int(quantity.get()),
                            )
                            if int(quantity.get()) > 0
                            else None
                        ),
                    ).grid(row=0, column=3, padx=10, pady=10, sticky="w")
                    row += 1

        item_frame = ctk.CTkScrollableFrame(
            right_bottom, width=750, height=300, fg_color=f_g
        )
        item_frame.grid(row=0, column=0, padx=10, pady=10, sticky="nsew")
        ctk.CTkLabel(item_frame, text="Your Order", font=self.font_t, text_color="#22c55e").grid(
            row=0, column=2, padx=10, pady=10, sticky="w"
        )
        ctk.CTkButton(item_frame, text="Clear Items", command=lambda: Clear(), width=100).grid(
            row=0, column=0, padx=10, pady=10, sticky="ew")

        def Search():
            query = self.search_var.get().strip().lower()
            # Clear only the items_frame (leaving the header fixed)
            for widget in items_frame.winfo_children():
                widget.destroy()

            row = 1
            found = False
            for course, items in self.menu_items.items():
                for item in items:
                    if query in item["item"].lower():
                        found = True
                        item_subframe = ctk.CTkFrame(items_frame, height=50, width=300, fg_color="red")
                        item_subframe.grid(
                            row=row, column=0, padx=10, pady=5, sticky="nsew"
                        )
                        ctk.CTkLabel(
                            item_subframe, text=item["item"], font=font_t
                        ).grid(row=0, column=0, padx=10, pady=10, sticky="w")
                        ctk.CTkLabel(
                            item_subframe, text=f"₹{item['price']}", font=font_t
                        ).grid(row=0, column=1, padx=10, pady=10, sticky="w")

                        spin = tk.Spinbox(item_subframe, from_=0, to=100, width=5)
                        spin.grid(row=0, column=2, padx=10, pady=10, sticky="w")

                        ctk.CTkButton(
                            item_subframe,
                            text="Add to Order",
                            font=font_t,
                            command=lambda i=item, s=spin: (
                                show_order(
                                    i["item"],
                                    i["price"],
                                    s.get(),
                                    Total=i["price"] * int(s.get()),
                                )
                                if int(s.get()) > 0
                                else None
                            ),
                        ).grid(row=0, column=3, padx=10, pady=10, sticky="w")
                        row += 1
                if not found:
                    ctk.CTkLabel(
                        items_frame,
                        text="No items found.",
                        text_color="red",
                        font=font_t,
                    ).grid(row=row, column=0, padx=10, pady=10, sticky="ew")

        def show_order(item, price, quantity, Total):

            # Initialize order_list if needed
            if not hasattr(self, "order_list"):
                self.order_list = []

            self.order_list.append(
                {"Item": item, "Price": price, "Quantity": quantity, "Total": Total}
            )

            # Order title

            self.count = 3
            Grand_total = 0
            

            for ordered_item in self.order_list:
                ordered_item_frame = ctk.CTkFrame(item_frame, width=800, fg_color=f_g)
                ctk.CTkButton(
                    item_frame, text="Clear Items", command=lambda: Clear(), width=100
                ).grid(row=0, column=0, padx=10, pady=10, sticky="ew")
                ordered_item_frame.grid(
                    row=self.count, column=0, padx=10, pady=5, sticky="nsew"
                )
                ctk.CTkLabel(
                    ordered_item_frame,
                    text=f"{ordered_item['Item']} - ₹{ordered_item['Price']} x {ordered_item['Quantity']} = ₹{ordered_item['Total']}",
                    font=self.font_t,
                ).grid(row=self.count, column=0, padx=10, pady=5, sticky="w")
                self.count += 1
                Grand_total += ordered_item["Total"]

            self.total_quantity = sum(item["Quantity"] for item in self.order_list)

            self.Grand_total = Grand_total
            self.apply_discount()


        def Clear():
            for widget in item_frame.winfo_children():
                widget.destroy()
            self.order_list = []
            ctk.CTkLabel(item_frame, text="Your Order", font=self.font_t, text_color="#22c55e").grid(
            row=0, column=3, padx=10, pady=10, sticky="w"
            )
            ctk.CTkButton(item_frame, text="Clear Items", command=lambda: Clear()).grid(
            row=0, column=0, padx=10, pady=10, sticky="ew")



        # billing your GUI setup

        Grand = ctk.CTkLabel(bottom_right_bottom, text="Grand Total: ₹0", font=font_t)
        Grand.grid(row=0, column=1, padx=10, pady=10, sticky="nsew")

        ctk.CTkLabel(Grand, text="Total Quantity", font=font_t).grid(
            row=1, column=0, padx=10, pady=10, sticky="nsew"
        )

        ctk.CTkLabel(
            Grand, text=f"Total_Quantity: {self.total_quantity}", font=font_t
        ).grid(row=1, column=2, padx=10, pady=10, sticky="nsew")

        self.discount_percentage = ctk.CTkEntry(Grand, placeholder_text="Discount %")
        self.discount_percentage.grid(row=2, column=0, padx=10, pady=10, sticky="nsew")

        self.apply_discount_button = ctk.CTkButton(
            Grand, text="Apply Discount", command=self.apply_discount
        )
        self.apply_discount_button.grid(
            row=2, column=2, padx=10, pady=10, sticky="nsew"
        )

        self.grand_total_label = ctk.CTkLabel(
            Grand, text="Grand Total: ₹0", font=font_t
        )
        self.grand_total_label.grid(row=3, column=0, padx=10, pady=10, sticky="nsew")

        self.print_button = ctk.CTkButton(
            Grand, text="Print", command=self.print_billing_summary
        )
        self.print_button.grid(row=4, column=0, padx=10, pady=10, sticky="nsew")

    def apply_discount(self):
        try:
            discount_str = self.discount_percentage.get()
            discount = float(discount_str) if discount_str else 0

            if not hasattr(self, "Grand_total"):
                self.Grand_total = 0

            if discount < 0 or discount > 100:
                self.grand_total_label.configure(text="Invalid discount (0–100%)")
                return

            self.discounted_total = self.Grand_total - (
                self.Grand_total * discount / 100
            )
            self.grand_total_label.configure(
                text=f"Grand Total after discount: ₹{self.discounted_total:.2f}"
            )

        except ValueError:
            self.grand_total_label.configure(text="Enter a valid discount %")

    def print_billing_summary(self, receptionist_name="sunny_reception"):

        import datetime

        if not hasattr(self, "order_list") or not self.order_list:
            ctk.CTkMessagebox.show_warning("Warning", "No items in the order to print.")
            return

        now = datetime.datetime.now()
        date_str = now.strftime("%d-%m-%Y")
        time_str = now.strftime("%I:%M %p")

        # Calculate subtotal and discount
        subtotal = sum(item["Total"] for item in self.order_list)
        discount_str = self.discount_percentage.get()
        discount_amount = 0.0
        discount_display = ""
        try:
            if "%" in discount_str:
                percent = float(discount_str.replace("%", "").strip())
                discount_amount = subtotal * (percent / 100)
                discount_display = f"Discount ({percent}%)"
            elif discount_str:
                discount_amount = float(discount_str)
                discount_display = "Discount"
        except ValueError:
            discount_display = "Discount (Invalid)"

        total = subtotal - discount_amount
        if total < 0:
            total = 0

        # Prepare formatted lines
        summary_lines = []
        summary_lines.append(
            "------------------------------------------------------------"
        )
        summary_lines.append("                  🍽️ Testy Meniya Treat 🍽️")
        summary_lines.append("                     Welcome to Our Restaurant")
        summary_lines.append(
            "------------------------------------------------------------"
        )
        summary_lines.append(f"Receptionist   : {receptionist_name}  (logged-in user)")
        summary_lines.append(f"Customer Name  : {self.c_name_entry.get()}")
        summary_lines.append(f"Phone Number   : {self.c_phone_entry.get()}")
        summary_lines.append(f"Date & Time    : {date_str} | {time_str}")
        summary_lines.append(
            "------------------------------------------------------------"
        )
        summary_lines.append("Items Ordered:")
        summary_lines.append(
            "------------------------------------------------------------"
        )
        summary_lines.append(f"{'Item':25} {'Qty':>5} {'Price':>8} {'Total':>8}")
        summary_lines.append(
            "------------------------------------------------------------"
        )

        for item in self.order_list:
            item_name = item["Item"][:25]
            qty = str(item["Quantity"])
            price = f"₹{item['Price']}"
            total_price = f"₹{item['Total']}"
            summary_lines.append(f"{item_name:25} {qty:>5} {price:>8} {total_price:>8}")

        summary_lines.append(
            "------------------------------------------------------------"
        )
        summary_lines.append(f"{'Subtotal':>40}   ₹{subtotal:.2f}")
        summary_lines.append(f"{discount_display:>40}  -₹{discount_amount:.2f}")
        summary_lines.append(
            "------------------------------------------------------------"
        )
        summary_lines.append(f"{'Grand Total':>40}   ₹{total:.2f}")
        summary_lines.append(
            "------------------------------------------------------------"
        )
        summary_lines.append("")
        summary_lines.append("Thank you for dining with us! 😊")
        summary_lines.append("We appreciate your visit and hope to see you again soon!")
        summary_lines.append("")

        summary_text = "\n".join(summary_lines)

        # Show print preview window with the formatted summary
        preview_window = ctk.CTkToplevel(self)
        preview_window.title("Print Preview")
        preview_window.geometry("600x300")

        # Use monospace font for better alignment
        monospace_font = ("Courier New", 10)

        text_box = ctk.CTkTextbox(
            preview_window, width=580, height=580, font=monospace_font
        )
        text_box.pack(padx=10, pady=10, fill="both", expand=True)
        text_box.insert("1.0", summary_text)
        text_box.configure(state="disabled")

        # Add a print button in the preview window
        def send_to_printer():
            import tempfile
            import os
            import platform
            import subprocess

            # Create a temporary text file
            with tempfile.NamedTemporaryFile(
                delete=False, suffix=".txt", mode="w", encoding="utf-8"
            ) as tmp_file:
                tmp_file.write(summary_text)
                temp_file_path = tmp_file.name

            # Open the print dialog depending on OS
            if platform.system() == "Windows":
                os.startfile(temp_file_path, "print")
            elif platform.system() == "Darwin":  # macOS
                subprocess.run(["lp", temp_file_path])
            else:  # Linux and others
                subprocess.run(["lp", temp_file_path])

        print_button = ctk.CTkButton(
            preview_window, text="Print", command=send_to_printer
        )
        print_button.pack(pady=5)

    def update_time(self):
        current_time = datetime.now().strftime("%A, %d %B %Y - %I:%M %p")
        self.time_label.configure(text=current_time)
        self.after(1000, self.update_time)

    def AI_fun(self):
        self.destroy()
        AI_app()

    


class AI_app(ctk.CTkToplevel):
    def __init__(self):
        super().__init__()

        self.title("Manual Mode")
        self.geometry("800x600")

        # Configure grid for resizing
        self.columnconfigure(0, weight=1)
        self.rowconfigure(0, weight=1)

        # Left top frame
        left_top = ctk.CTkFrame(self, fg_color="#34568B")
        left_top.grid(row=0, column=0, padx=20, pady=20, sticky="nsew")
        left_top.columnconfigure((0, 1), weight=1)

        # Label on top of frame
        ctk.CTkLabel(left_top, text="AI Mode", font=("Arial", 24)).grid(
            row=0, column=0, columnspan=2, pady=20
        )

        # Buttons
        ai_button = ctk.CTkButton(
            left_top,
            text="AI",
            font=("Arial", 14),
            command=self.AI_fun,
            height=100,
            width=100,
        )
        ai_button.grid(row=1, column=0, padx=30, pady=20, sticky="e")

        manual_button = ctk.CTkButton(
            left_top,
            text="Manual",
            font=("Arial", 14),
            command=self.main_app,
            height=100,
            width=100,
        )
        manual_button.grid(row=1, column=1, padx=30, pady=20, sticky="w")

    def AI_fun(self):
        self.withdraw()  # Hide current window
        # Open a new AI window or logic
        new_window = AI_app()  # Creates another toplevel
        new_window.focus()

    def main_app(self):
        self.destroy()
        Main_app()


app = LoginApp()
app.mainloop()
