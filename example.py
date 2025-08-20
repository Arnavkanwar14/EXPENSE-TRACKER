import customtkinter as ck
import tkinter as tk
import os

ck.set_appearance_mode("dark")
ck.set_default_color_theme("dark-blue")

class App(ck.CTk):
    WIDTH = 340
    HEIGHT = 650

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.title("Expense Tracker")
        self.resizable(False, False)

        screenHeight = self.winfo_screenheight()
        screenWidth = self.winfo_screenwidth()

        x = (screenWidth / 2) - (App.WIDTH / 2)
        y = (screenHeight / 2) - (App.HEIGHT / 2)

        self.geometry(f"{App.WIDTH}x{App.HEIGHT}+{int(x)}+{int(y)}")
        self.config(background="#2E2E2E")

        self.protocol("WM_DELETE_WINDOW", self.on_closing)

        self.transactions = []  # List to store transactions
        self.bill_splitter_entries = []  # List to store bill splitter entries

        self.load_transactions()
        self.load_bill_splitter_entries()

        self.InsertButton = ck.CTkButton(
            self,
            text="+",
            fg_color="#6A0DAD",
            corner_radius=5,
            font=("Arial", 14),
            width=30,
            height=30,
            hover=False,
            command=self.EntryAnimation
        )
        self.InsertButton.pack(
            side=tk.BOTTOM, fill=tk.Y, expand=False, pady=20, ipady=10, ipadx=10
        )

        self.PlusLabel = tk.Label(
            self.InsertButton,
            bg="#6A0DAD",
            text="+",
            font=("Arial", 12, "bold"),
        )
        self.PlusLabel.place(relx=0.5, rely=0.5, anchor="center")

        self.space = ck.CTkFrame(
            self, fg_color="#1C1C1C", height=1, corner_radius=0
        )
        self.space.pack(side=tk.BOTTOM, fill=tk.X, expand=False, padx=40)

        self.NameFrame = ck.CTkFrame(self, fg_color="#2E2E2E")
        self.NameFrame.pack(side=tk.TOP, fill=tk.X, expand=False)
        self.NameLabel = tk.Label(
            self.NameFrame,
            text="Expense Tracker",
            bg="#2E2E2E",
            fg="#6A0DAD",
            justify=tk.LEFT,
            font=("Arial", 20, "bold")
        )
        self.NameLabel.pack(fill=tk.BOTH, expand=False)
        self.space = ck.CTkFrame(
            self, fg_color="#2E2E2E", height=30, corner_radius=0
        )
        self.space.pack(side=tk.TOP, fill=tk.X, expand=False)

        self.left_space = ck.CTkFrame(
            self,
            fg_color="#2E2E2E",
            width=20,
            corner_radius=0
        )
        self.left_space.pack(side=tk.LEFT, fill=tk.Y, expand=False)

        self.right_space = ck.CTkFrame(
            self,
            fg_color="#2E2E2E",
            width=20,
            corner_radius=0
        )
        self.right_space.pack(side=tk.RIGHT, fill=tk.Y, expand=False)

        self.top_space = ck.CTkFrame(
            self,
            fg_color="#2E2E2E",
            height=5, 
            corner_radius=0
        )
        self.top_space.pack(side=tk.TOP, fill=tk.X, expand=False)

        self.CardFrame = ck.CTkFrame(self, fg_color="#2E2E2E", highlightthickness=0)  # Update the background color and remove borders
        self.CardFrame.pack(side=tk.TOP, fill=tk.X, expand=True, padx=10, pady=(10, 0))

        self.Title = tk.Label(
            self.CardFrame, text="BALANCE", bg="#2E2E2E", fg="#e5e5e5", font=("Arial", 14, "bold"), highlightthickness=0  # Match background color and remove borders
        )
        self.Title.pack(side=tk.TOP, pady=5, anchor="center")

        self.Balance = tk.Label(
            self.CardFrame,
            text="$0.00",
            bg="#2E2E2E",  # Match background color
            font=("Arial", 18, "bold"),
            highlightthickness=0  # Remove borders
        )
        self.Balance.pack(side=tk.TOP, pady=5, anchor="center")

        self.InOutFrame = ck.CTkFrame(self.CardFrame, fg_color="#2E2E2E", highlightthickness=0)  # Match background color and remove borders
        self.InOutFrame.pack(side=tk.TOP, fill=tk.X, expand=False, pady=10)

        self.InFrame = ck.CTkFrame(
            self.InOutFrame,
            fg_color="#2E2E2E",  # Match background color
            highlightthickness=0  # Remove borders
        )
        self.InFrame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=5)

        self.SpentLabel = tk.Label(
            self.InFrame,
            text="INCOME",
            bg="#2E2E2E",  # Match background color
            justify="left",
            font=("Arial", 10, "bold"),
            fg="#e5e5e5",
            highlightthickness=0  # Remove borders
        )
        self.SpentLabel.pack(side=tk.TOP, fill=tk.X, expand=False, anchor="w", padx=10)

        self.SpentValueLabel = tk.Label(
            self.InFrame,
            text="$0.00",
            bg="#2E2E2E",  # Match background color
            font=("Arial", 12, "bold"),
            justify="left",
            highlightthickness=0  # Remove borders
        )
        self.SpentValueLabel.pack(
            side=tk.TOP, fill=tk.X, expand=True, anchor="w", padx=10
        )

        self.OutFrame = ck.CTkFrame(
            self.InOutFrame, fg_color="#2E2E2E", highlightthickness=0  # Match background color and remove borders
        )
        self.OutFrame.pack(
            side=tk.LEFT,
            fill=tk.BOTH,
            expand=True,
            padx=5,
        )
        self.ExpensesLabel = tk.Label(
            self.OutFrame,
            text="EXPENSE",
            bg="#2E2E2E",  # Match background color
            justify="left",
            font=("Arial", 10, "bold"),
            fg="#e5e5e5",
            highlightthickness=0  # Remove borders
        )
        self.ExpensesLabel.pack(
            side=tk.TOP, fill=tk.X, expand=False, anchor="w", padx=10
        )

        self.ExpensesValueLabel = tk.Label(
            self.OutFrame,
            text="$0.00",
            bg="#2E2E2E",  # Match background color
            font=("Arial", 12, "bold"),
            justify="left",
            width=0,
            highlightthickness=0  # Remove borders
        )
        self.ExpensesValueLabel.pack(
            side=tk.TOP, fill=tk.X, expand=True, anchor="w", padx=10
        )

        self.ButtonFrame = ck.CTkFrame(self, fg_color="#6A0DAD")
        self.ButtonFrame.pack(side=tk.TOP, fill=tk.X, expand=False)
        self.ButtonTop = ck.CTkFrame(self.ButtonFrame, fg_color="purple", height=50)
        self.ButtonTop.pack(side=tk.TOP, fill=tk.X, expand=False)

        self.TransactionLabel = tk.Label(
            self.ButtonTop,
            text="Transactions",
            bg="#2E2E2E",
            font=("Arial", 10, "bold"),
            fg="#6A0DAD",
        )
        self.TransactionLabel.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.BillSplitterLabel = tk.Label(
            self.ButtonTop,
            text="Bill Splitter",
            bg="#2E2E2E",
            font=("Arial", 10, "bold"),
            fg="#6A0DAD",
        )
        self.BillSplitterLabel.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        self.LineFrame = ck.CTkFrame(
            self.ButtonFrame, fg_color="#2E2E2E", height=20
        )
        self.LineFrame.pack(
            side=tk.TOP,
            fill=tk.X,
            expand=False,
        )

        self.InFramel = ck.CTkFrame(
            self.LineFrame, fg_color="#2E2E2E", width=3, height=20
        )
        self.InFramel.pack(
            side=tk.RIGHT,
            fill=tk.X,
            expand=True,
        )

        self.TransactionLine = ck.CTkFrame(
            self.InFramel, height=3, fg_color="#6A0DAD", width=3
        )
        self.TransactionLine.pack(side=tk.LEFT, fill=tk.X, expand=True, pady=10)

        self.BillSplitterLine = ck.CTkFrame(
            self.InFramel, height=3, fg_color="#bbbbbb", width=3
        )
        self.BillSplitterLine.pack(side=tk.RIGHT, fill=tk.X, expand=True, pady=10)

        # Main content area for both tabs
        self.content_frame = ck.CTkFrame(self, fg_color="#2E2E2E")
        self.content_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)

        #  content for Transactions
        self.transaction_frame = ck.CTkFrame(self.content_frame, fg_color="#2E2E2E")
        self.TransactionListbox = tk.Listbox(self.transaction_frame, bg="#2E2E2E", fg="#e5e5e5", font=("Arial", 15), highlightthickness=0, borderwidth=0)
        self.TransactionListbox.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.transaction_frame.grid(row=0, column=0, sticky="nsew")

        #  content for Bill Splitter
        self.bill_splitter_frame = ck.CTkFrame(self.content_frame, fg_color="#2E2E2E")
        self.bill_splitter_label = tk.Label(self.bill_splitter_frame, bg="#2E2E2E", fg="#e5e5e5", font=("Arial", 15), anchor="nw", justify="left")
        self.bill_splitter_label.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=10)
        self.bill_splitter_frame.grid(row=0, column=0, sticky="nsew")

        self.EntryForm = ck.CTkFrame(self, fg_color="#2E2E2E")
        self.EntryForm.grid_columnconfigure((0, 3), minsize=40)
        self.EntryForm.grid_rowconfigure((0, 12), minsize=20)
        self.EntryForm.grid_rowconfigure((3, 6, 8, 10), minsize=20)
        self.EntryForm.grid_columnconfigure((1, 2), weight=1)
        self.EntryForm.grid_rowconfigure((1, 2, 4, 5, 7, 9, 11), weight=1)

        self.QuantityLabel = tk.Label(
            self.EntryForm,
            text="Amount",
            bg="#2E2E2E",
            font=("Arial", 10, "bold"),
            justify="center",
            fg="grey75",
            highlightthickness=0  # Remove borders
        )
        self.QuantityLabel.grid(row=1, column=1, columnspan=2, sticky="nsew")
        self.QuantityEntry = ck.CTkEntry(
            self.EntryForm, fg_color="#6A0DAD", border_width=0, justify="left", highlightthickness=0  # Remove borders
        )
        self.QuantityEntry.grid(row=2, column=1, columnspan=2, sticky="swe")
        self.UnderLineEntry = ck.CTkFrame(
            self.QuantityEntry, fg_color="white", height=1
        )
        self.UnderLineEntry.grid(row=0, column=0, sticky="swe")

        #  Description Entry
        self.DescriptionLabel = tk.Label(
            self.EntryForm,
            text="Description",
            bg="#2E2E2E",  # Match background color
            font=("Arial", 10, "bold"),
            justify="left",
            fg="grey75",
            highlightthickness=0  # Remove borders
        )
        self.DescriptionLabel.grid(row=4, column=1, columnspan=2, sticky="we")
        self.DescriptionEntry = ck.CTkEntry(
            self.EntryForm, fg_color="#2E2E2E", border_width=0, justify="left", highlightthickness=0  # Match background color and remove borders
        )
        self.DescriptionEntry.grid(row=5, column=1, columnspan=2, sticky="swe")

        self.TypeMenu = ck.CTkOptionMenu(
            self.EntryForm,
            state="readonly",
            fg_color="#6A0DAD",
            button_color="#6A0DAD",
            values=["Spent", "Income"],
        )
        self.TypeMenu.grid(row=7, column=1, columnspan=1, sticky="we")
        self.TypeMenu.set("Select type...")

        self.SplitOptionMenu = ck.CTkOptionMenu(
            self.EntryForm,
            state="readonly",
            fg_color="#6A0DAD",
            button_color="#6A0DAD",
            values=["Split", "Paid by you"]
        )

        self.ContactLabel = tk.Label(
            self.EntryForm,
            text="Contact Name",
            bg="#2E2E2E",
            font=("Arial", 10, "bold"),
            justify="left",
            fg="grey75",
            highlightthickness=0  # Remove borders
        )
        self.ContactEntry = ck.CTkEntry(
            self.EntryForm, fg_color="#6A0DAD", border_width=0, justify="left", highlightthickness=0  # Remove borders
        )

        self.ButtonFrame = ck.CTkFrame(self.EntryForm, fg_color="#2E2E2E")
        self.ButtonFrame.grid(row=11, column=1, columnspan=2, sticky="nswe")
        self.SubmitButton = ck.CTkButton(
            self.ButtonFrame,
            text="Submit",
            fg_color="#6A0DAD",
            corner_radius=10,
            width=0,
            hover=None,
            command=self.add_transaction
        )
        self.SubmitButton.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, ipadx=10)

        self.CancelButton = ck.CTkButton(
            self.ButtonFrame,
            text="Cancel",
            fg_color="#6A0DAD",
            corner_radius=10,
            width=0,
            command=self.RemoveEntryForm,
            hover=None,
        )
        self.CancelButton.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=5, ipadx=10)

        # Initialize the tab selection
        self.current_tab = "Transactions"

        self.MoveRight(None)
        self.KeyBindings()

    def KeyBindings(self):
        self.TransactionLabel.bind("<Button-1>", lambda e: self.MoveRight(e))
        self.BillSplitterLabel.bind("<Button-1>", lambda e: self.MoveCenter(e))

    def MoveRight(self, event):
        self.current_tab = "Transactions"
        self.TransactionLine.configure(fg_color="#6A0DAD")
        self.TransactionLabel.configure(fg="#6A0DAD")
        self.BillSplitterLine.configure(fg_color="#bbbbbb")
        self.BillSplitterLabel.configure(fg="#bbbbbb")
        self.transaction_frame.tkraise()

    def MoveCenter(self, event):
        self.current_tab = "Bill Splitter"
        self.TransactionLine.configure(fg_color="#bbbbbb")
        self.TransactionLabel.configure(fg="#bbbbbb")
        self.BillSplitterLine.configure(fg_color="#6A0DAD")
        self.BillSplitterLabel.configure(fg="#6A0DAD")
        self.bill_splitter_frame.tkraise()

    def RemoveEntryForm(self):
        self.EntryForm.place_forget()

    def EntryAnimation(self):
        self.clear_entry_fields()  
        if self.current_tab == "Transactions":
            self.QuantityLabel.config(text="Amount")
            self.DescriptionLabel.grid(row=4, column=1, columnspan=2, sticky="we")
            self.DescriptionEntry.grid(row=5, column=1, columnspan=2, sticky="swe")
            self.TypeMenu.grid(row=7, column=1, columnspan=1, sticky="we")
            self.ContactLabel.grid_forget()
            self.ContactEntry.grid_forget()
            self.SplitOptionMenu.grid_forget()
        elif self.current_tab == "Bill Splitter":
            self.QuantityLabel.config(text="Total Amount")
            self.DescriptionLabel.grid_forget()
            self.DescriptionEntry.grid_forget()
            self.TypeMenu.grid_forget()
            self.ContactLabel.grid(row=4, column=1, columnspan=2, sticky="we")
            self.ContactEntry.grid(row=5, column=1, columnspan=2, sticky="swe")
            self.SplitOptionMenu.grid(row=7, column=1, columnspan=2, sticky="we", pady=(10, 0))  
            self.SplitOptionMenu.set("Select type...")
        self.EntryForm.place(relx=0.5, rely=0.5, anchor="center")

    def clear_entry_fields(self):
        self.QuantityEntry.delete(0, tk.END)
        self.DescriptionEntry.delete(0, tk.END)  
        self.TypeMenu.set("Select type...")
        self.ContactEntry.delete(0, tk.END)
        self.SplitOptionMenu.set("")

    def show_transaction_list(self):
        self.TransactionListbox.delete(0, tk.END)
        for txn in self.transactions:
            amount_text = f"-${txn['amount']:.2f}" if txn['type'] == "Spent" else f"+${txn['amount']:.2f}"
            self.TransactionListbox.insert(tk.END, f"{txn['description']}: {amount_text}")

    def show_bill_splitter_list(self):
        self.bill_splitter_label.config(text="\n".join([f"{entry['contact']} owes you ${entry['amount']:.2f}" for entry in self.bill_splitter_entries]))

    def update_ui(self):
        self.Balance.config(text=f"${self.calculate_balance():,.2f}")
        self.SpentValueLabel.config(text=f"+${self.calculate_income():,.2f}")
        self.ExpensesValueLabel.config(text=f"-${self.calculate_expenses():,.2f}")
        self.show_transaction_list()
        self.show_bill_splitter_list()
        self.save_transactions()
        self.save_bill_splitter_entries()

    def calculate_balance(self):
        return sum(txn['amount'] if txn['type'] == "Income" else -txn['amount'] for txn in self.transactions)

    def calculate_income(self):
        return sum(txn['amount'] for txn in self.transactions if txn['type'] == "Income")

    def calculate_expenses(self):
        return sum(txn['amount'] for txn in self.transactions if txn['type'] == "Spent")

    def add_transaction(self):
        amount = float(self.QuantityEntry.get())
        description = self.DescriptionEntry.get() 

        if self.current_tab == "Transactions":
            type_ = self.TypeMenu.get()
            self.transactions.append({
                'description': description,
                'amount': amount,
                'type': type_,
            })
     

        elif self.current_tab == "Bill Splitter":
            contact_name = self.ContactEntry.get()
            split_option = self.SplitOptionMenu.get()
            description = "Bill Splitter"
            type_ = "Spent"
            self.transactions.append({
                'description': description,
                'amount': amount,
                'type': type_,
            })
            if split_option == "Split":
                owed_amount = amount / 2
            elif split_option == "Paid by you":
                owed_amount = amount
            self.bill_splitter_entries.append({
                'contact': contact_name,
                'amount': owed_amount,
            })

        self.update_ui()
        self.RemoveEntryForm()

    def save_transactions(self):
        with open("transactiondata.txt", "w") as file:
            for txn in self.transactions:
                file.write(f"{txn['description']},{txn['amount']},{txn['type']}\n")

    def load_transactions(self):
        if os.path.exists("transactiondata.txt"):
            with open("transactiondata.txt", "r") as file:
                for line in file:
                    description, amount, type_ = line.strip().split(",")
                    self.transactions.append({
                        'description': description,
                        'amount': float(amount),
                        'type': type_,
                    })

    def save_bill_splitter_entries(self):
        with open("billsplitterdata.txt", "w") as file:
            for entry in self.bill_splitter_entries:
                file.write(f"{entry['contact']},{entry['amount']}\n")

    def load_bill_splitter_entries(self):
        if os.path.exists("billsplitterdata.txt"):
            with open("billsplitterdata.txt", "r") as file:
                for line in file:
                    contact, amount = line.strip().split(",")
                    self.bill_splitter_entries.append({
                        'contact': contact,
                        'amount': float(amount),
                    })

    def on_closing(self, event=0):
        self.save_transactions()
        self.save_bill_splitter_entries()
        self.destroy()

    def start(self):
        self.mainloop()

if __name__ == "__main__":
    app = App()
    app.start()
