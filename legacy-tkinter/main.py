import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
from datetime import datetime
import logging
from PIL import Image, ImageTk
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_DIR = os.path.join(BASE_DIR, "images")
COMPANY_LOGO_PATH = os.path.join(IMAGE_DIR,"Company Logo.png")
ROLEX_LOGO_PATH = os.path.join(IMAGE_DIR, "Rolex_logo.jpg")
TUDOR_LOGO_PATH = os.path.join(IMAGE_DIR,"Tudor_logo.png")

LOG_FILE = "walk_in_customer.log"       #logs

logging.basicConfig(
    filename=LOG_FILE,
    level=logging.DEBUG,
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logging.info("APPLICATION STARTING")

DATABASE_FILE = "walk_in_customers.db"      #DB

try:
    logging.info("Connecting to database: %s", DATABASE_FILE)
    connection = sqlite3.connect(DATABASE_FILE)
    cursor = connection.cursor()
    logging.info("Database connection successful.")

except Exception as error:
    logging.exception("Database connection failed: %s",error)
    raise

try:                #Table creation

    logging.info("Checking database table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS walk_in_customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            date_of_service TEXT,
            model_no TEXT,
            serial_no TEXT,
            dial TEXT,
            bracelet TEXT,
            screws TEXT,
            links TEXT,
            customer_name TEXT,
            customer_phone TEXT,
            service_type TEXT,
            created_at TEXT,
            quoted_price REAL,
            notes TEXT
        )
    """)
    connection.commit()
    logging.info("Database table checked successfully.")

except Exception as error:
    logging.exception("Error creating database table: %s",error)
    connection.close()
    raise

try:                #Date of service
    cursor.execute("PRAGMA table_info(walk_in_customers)")
    columns = cursor.fetchall()
    column_names = [
        column[1]
        for column in columns
    ]

    logging.debug("Existing database columns: %s",column_names)

    if "date_of_service" not in column_names:
        logging.info("date_of_service column not found. Adding it...")
        cursor.execute("""ALTER TABLE walk_in_customers
            ADD COLUMN date_of_service TEXT""")
        connection.commit()
        logging.info( "date_of_service column added successfully.")

    if "notes" not in column_names:
        logging.info("notes column not found. Adding it...")
        cursor.execute("""ALTER TABLE walk_in_customers
            ADD COLUMN notes TEXT""")
        connection.commit()
        logging.info("notes column added successfully.")

    if "quoted_price" not in column_names:
        logging.info("quoted_price column not found. Adding it...")
        cursor.execute("""ALTER TABLE walk_in_customers
                ADD COLUMN quoted_price REAL""")
        connection.commit()
        logging.info(
            "quoted_price column added successfully.")

except Exception as error:
     logging.exception("Error checking database columns: %s",error)
     raise

logging.info("Creating main window...") #main func

root = tk.Tk()
root.title("WALK-IN CUSTOMER DATA ENTRY")
WINDOW_WIDTH = 850
WINDOW_HEIGHT = 970

root.geometry( f"{WINDOW_WIDTH}x{WINDOW_HEIGHT}")
root.resizable(False, False)

company_logo_image = Image.open(COMPANY_LOGO_PATH)

#background image
BACKGROUND_WIDTH = 800
BACKGROUND_HEIGHT = 900

company_logo_image = company_logo_image.resize((BACKGROUND_WIDTH, BACKGROUND_HEIGHT),Image.Resampling.LANCZOS)
company_logo_photo = ImageTk.PhotoImage(company_logo_image)
background_label = tk.Label(root,image=company_logo_photo,bd=0,bg="#F8F5F0")
background_x = (WINDOW_WIDTH - BACKGROUND_WIDTH) // 2
background_y = (WINDOW_HEIGHT - BACKGROUND_HEIGHT) // 2
background_label.place(x=background_x,y=background_y,width=BACKGROUND_WIDTH,height=BACKGROUND_HEIGHT)

logging.info("Main window created.")

#variable-to keep track of which service the user selected
service_var = tk.StringVar()
adjustment_type_var = tk.StringVar()
quoted_price_var = tk.StringVar()

def service_changed():

    service = service_var.get()
    logging.info("Service selected: %s",service)

    if service == "Link Adjustments":
        logging.info("Link Adjustments selected")
        adjustment_section.pack(fill="x",pady=(8,5))

    else:
        logging.info("Non-link service selected. Hiding adjustment controls")
        adjustment_section.pack_forget()

        adjustment_type_var.set("")
        adjustment_number_entry.delete(0,tk.END)
        logging.info("Link adjustment section hidden.")

    if service == "Estimation":
        logging.info("Showing Quoted Price controls")
        quoted_price_section.pack(fill="x",pady=(8, 5))

    else:
        logging.info("Hiding Quoted Price controls")
        quoted_price_section.pack_forget()
        quoted_price_var.set("")

def save_customer():
    logging.info("SAVE BUTTON CLICKED")

    try:
        date_of_service = (date_entry.get().strip())
        model_no = (model_entry.get().strip())
        serial_no = (serial_entry.get().strip())
        dial = (dial_entry.get().strip())
        bracelet = (bracelet_entry.get().strip())
        screws = (screws_entry.get().strip())
        links = (links_entry.get().strip())
        notes = notes_text.get("1.0", tk.END).strip()
        customer_name = (name_entry.get().strip())
        customer_phone = (phone_entry.get().strip())
        service_type = (service_var.get().strip())

        logging.debug("Date of service: %s",date_of_service)
        logging.debug("Model: %s",model_no)
        logging.debug("Serial: %s",serial_no)
        logging.debug("Customer: %s",customer_name)
        logging.debug("Service: %s",service_type)

        if not date_of_service:                                         #validation
            logging.warning("Validation failed: Date of service empty.")

            messagebox.showerror("Missing Information","Please enter the date of service.")
            date_entry.focus()
            return

        if not model_no:
            logging.warning("Validation failed: Model number empty.")

            messagebox.showerror("Missing Information","Please enter Model #.")
            model_entry.focus()
            return

        if not serial_no:
            logging.warning("Validation failed: Serial number empty.")

            messagebox.showerror("Missing Information","Please enter Serial #.")
            serial_entry.focus()
            return

        if not customer_name:
            logging.warning("Validation failed: Customer name empty.")

            messagebox.showerror("Missing Information","Please enter customer name.")
            name_entry.focus()
            return

        if not customer_phone:
            logging.warning("Validation failed: Customer phone empty.")

            messagebox.showerror("Missing Information","Please enter customer phone number.")
            phone_entry.focus()
            return

        if not service_type:
            logging.warning("Validation failed: No service selected.")

            messagebox.showerror("Missing Information","Please select the type of service.")
            return

        logging.info("Basic validation successful.")
#estimaion-validation
        quoted_price = None

        if service_type == "Estimation":
            quoted_price = quoted_price_entry.get().strip()

            logging.debug("Quoted Price: %s",quoted_price)
            if not quoted_price:
                logging.warning("Validation failed: Quoted Price is empty.")

                messagebox.showerror("Missing Information","Please enter the Quoted Price (SAR).")
                quoted_price_entry.focus()
                return

            try:
                quoted_price = float(quoted_price)
                if quoted_price <= 0:
                    raise ValueError
            except ValueError:
                logging.warning("Invalid quoted price: %s",quoted_price)

                messagebox.showerror("Invalid Price","Quoted Price must be a positive number.")
                quoted_price_entry.focus()
                return
#decimal stores
            quoted_price = round(quoted_price, 2)
            logging.info("Quoted Price accepted: %.2f SAR",quoted_price)

        if service_type == "Link Adjustments":                      #link adjustments
            logging.info("Processing Link Adjustments.")

            adjustment_type = (adjustment_type_var.get().strip())
            adjustment_number = (adjustment_number_entry.get().strip())
            logging.debug("Adjustment type: %s",adjustment_type)
            logging.debug("Adjustment number: %s",adjustment_number)

            if not adjustment_type:
                logging.warning("No link adjustment type selected.")

                messagebox.showerror("Missing Information","Please select Added or Removed.")
                adjustment_type_combo.focus()
                return

            if not adjustment_number:
                logging.warning("Link adjustment number empty.")

                messagebox.showerror("Missing Information","Please enter the number of links.")
                adjustment_number_entry.focus()
                return

            try:
                adjustment_number = int(adjustment_number)

                if adjustment_number <= 0:
                    raise ValueError

            except ValueError:
                logging.warning("Invalid link number: %s",adjustment_number)

                messagebox.showerror("Invalid Number","Number of links must be a positive whole number.")
                adjustment_number_entry.focus()
                return

            if adjustment_type == "Added":
                links = f"{adjustment_number} added"
            else:
                links = f"{adjustment_number} removed"
            logging.info("Link adjustment recorded as: %s",links)

#timestamp creation
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        logging.info("Created timestamp: %s",created_at)

#DB Insert
        logging.info("Inserting customer into database...")

        cursor.execute("""
            INSERT INTO walk_in_customers (
                date_of_service,
                model_no,
                serial_no,
                dial,
                bracelet,
                screws,
                links,
                customer_name,
                customer_phone,
                notes,
                quoted_price,
                service_type,
                created_at
            )
            VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?)
        """, (
            date_of_service,
            model_no,
            serial_no,
            dial,
            bracelet,
            screws,
            links,
            customer_name,
            customer_phone,
            notes,
            quoted_price,
            service_type,
            created_at
        ))
        connection.commit()
        record_id = cursor.lastrowid
        logging.info("Customer saved successfully.")
        logging.info("New record ID: %s",record_id)
#success message
        messagebox.showinfo("Success",f"Customer information saved successfully!\n\n" f"Record ID: {record_id}")
#clearing form
        clear_form()
        logging.info("Save process completed successfully.")

    except Exception as error:
        logging.exception("UNEXPECTED ERROR while saving customer: %s",error)
        messagebox.showerror("Error","An unexpected error occurred.\n\n" "Please check walk_in_customer.log")

def clear_form():
    logging.info("Clearing form...")

    date_entry.delete(0, tk.END)
    model_entry.delete(0,tk.END)
    serial_entry.delete(0,tk.END)
    dial_entry.delete(0,tk.END)
    bracelet_entry.delete(0,tk.END)
    screws_entry.delete(0,tk.END)
    links_entry.delete(0,tk.END)
    name_entry.delete(0,tk.END)
    phone_entry.delete( 0,tk.END)
    notes_text.delete("1.0", tk.END)

    service_var.set("")
    adjustment_type_var.set("")
    adjustment_number_entry.delete(0,tk.END)
    adjustment_label.grid_remove()
    adjustment_frame.grid_remove()

    quoted_price_var.set("")
    quoted_price_section.pack_forget()

    set_today_date()
    model_entry.focus()
    logging.info("Form cleared successfully.")

def set_today_date():
    today = datetime.now().strftime("%Y-%m-%d")
    date_entry.delete(0,tk.END)
    date_entry.insert(0, today)
    logging.debug("Date field set to: %s",today)

def close_application():
    logging.info( "Application closing...")
    try:
        connection.commit()
        connection.close()
        logging.info("Database connection closed successfully.")

    except Exception as error:
        logging.exception("Error closing database: %s",error)

    root.destroy()
    logging.info("Application closed.")
#title creation
header_frame = tk.Frame(root,bg="#FFFFFF", height=100)
header_frame.pack(fill="x",padx=25,pady=(15, 10))
header_frame.pack_propagate(False)

rolex_image = Image.open(ROLEX_LOGO_PATH)
rolex_image.thumbnail((100, 75),Image.Resampling.LANCZOS)
rolex_photo = ImageTk.PhotoImage(rolex_image)
rolex_label = tk.Label(header_frame,image=rolex_photo, bg="#FFFFFF",bd=0)
rolex_label.pack(side="left",padx=20)

title_label = tk.Label(header_frame,text="WALK-IN CUSTOMER DATA ENTRY",font=("Arial", 20, "bold"),bg="#FFFFFF",fg="#8B6F47")
title_label.pack(side="left",expand=True)

tudor_image = Image.open(TUDOR_LOGO_PATH)
tudor_image.thumbnail((100, 75),Image.Resampling.LANCZOS)
tudor_photo = ImageTk.PhotoImage(tudor_image)
tudor_label = tk.Label(header_frame,image=tudor_photo,bg="#FFFFFF",bd=0)
tudor_label.pack(side="right",padx=20)

#frame creation
form_frame = tk.Frame(root,bg="#F8F5F0")
form_frame.pack(padx=40,pady=10)

#customer info frame
customer_frame = tk.LabelFrame(form_frame,text=" Customer Information ",font=("Arial", 11, "bold"),bg="#FFFFFF",
fg="#8B6F47",bd=2,relief="solid",padx=15,pady=10)
customer_frame.grid(row=0,column=0,padx=10,pady=10,sticky="ew")

#watch frame
watch_frame = tk.LabelFrame(form_frame,text=" Watch Information ",font=("Arial", 11, "bold"),bg="#FFFFFF",fg="#8B6F47",
bd=2,relief="solid",padx=15,pady=10)
watch_frame.grid(row=1,column=0,padx=10,pady=10,sticky="ew")

#service frame
service_section = tk.LabelFrame(form_frame,text=" Type of Service ",font=("Arial", 11, "bold"),bg="#FFFFFF",fg="#8B6F47",
bd=2,relief="solid",padx=15,pady=10)
service_section.grid(row=2,column=0,padx=10,pady=10,sticky="ew")

#Date of service
tk.Label(customer_frame,text="Date of Service:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=0,column=0,sticky="w",pady=8)
date_entry = tk.Entry(customer_frame,width=40,bg="#FFFFFF",relief="solid")
date_entry.grid(row=0,column=1,pady=8,padx=(20, 0))
set_today_date()

#Model#
tk.Label(watch_frame,text="Model #:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=0,column=0,sticky="w",pady=8)
model_entry = tk.Entry(watch_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
model_entry.grid(row=0,column=1,pady=8,padx=(20, 0))

#Serial#
tk.Label(watch_frame,text="Serial #:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=1,column=0,sticky="w",pady=8)
serial_entry = tk.Entry(watch_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
serial_entry.grid(row=1,column=1,pady=8,padx=(20, 0))

#Dial
tk.Label(watch_frame,text="Dial:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=2,column=0,sticky="w",pady=8)
dial_entry = tk.Entry(watch_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
dial_entry.grid(row=2,column=1,pady=8,padx=(20, 0))

#Bracelet
tk.Label(watch_frame,text="Bracelet:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=3,column=0,sticky="w",pady=8)
bracelet_entry = tk.Entry(watch_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
bracelet_entry.grid(row=3,column=1,pady=8,padx=(20, 0))

#screws
tk.Label(watch_frame,text="Screws:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=4,column=0,sticky="w",pady=8)
screws_entry = tk.Entry(watch_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
screws_entry.grid(row=4,column=1,pady=8,padx=(20, 0))

#Link
tk.Label(watch_frame,text="Links:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=5,column=0,sticky="w",pady=8)
links_entry = tk.Entry(watch_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
links_entry.grid(row=5,column=1,pady=8,padx=(20, 0))

#notes box
tk.Label(watch_frame,text="Notes:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=6,column=0,sticky="w",pady=8)
notes_text = tk.Text(watch_frame,width=52,height=4,bg="#FFFFFF",relief="solid",bd=1,wrap="word")
notes_text.grid(row=6,column=1,pady=8,padx=(20, 0))

#Customer name
tk.Label(customer_frame,text="Customer Name:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=1,column=0,sticky="w",pady=8)
name_entry = tk.Entry(customer_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
name_entry.grid(row=1,column=1,pady=8,padx=(20, 0))

#customer number
tk.Label(customer_frame,text="Customer Phone:",font=("Arial", 11),bg="#FFFFFF",fg="#333333").grid(row=2,column=0,sticky="w",pady=8)
phone_entry = tk.Entry(customer_frame,width=40,bg="#FFFFFF",relief="solid",bd=1)
phone_entry.grid(row=2,column=1,pady=8,padx=(20, 0))

#Type of service
service_section = tk.LabelFrame(form_frame,text=" Type of Service ",font=("Arial", 11, "bold"),fg="#8B6F47",bd=2,relief="solid",
padx=15,pady=10,bg="white",highlightbackground="#C8A27A",highlightthickness=1)
service_section.grid(row=2,column=0, padx=10,pady=10,sticky="ew")

service_frame = tk.Frame(service_section,bg="#FFFFFF")
service_frame.pack(fill="x")

#link adjustments- radio button
tk.Radiobutton(service_frame,text="Link Adjustments", variable=service_var,value="Link Adjustments",command=service_changed,
bg="#FFFFFF",fg="#333333",activebackground="#FFFFFF",selectcolor="#D2B48C").grid(row=0,column=0,sticky="w",padx=5,pady=5)

#estimation- radio button
tk.Radiobutton(service_frame,text="Estimation", variable=service_var,value="Estimation",command=service_changed,
bg="#FFFFFF",fg="#333333",activebackground="#FFFFFF",selectcolor="#D2B48C").grid(row=0,column=1,sticky="w",padx=15,pady=5)

#cleaning- radio button
tk.Radiobutton(service_frame,text="Cleaning", variable=service_var,value="Cleaning",command=service_changed,
bg="#FFFFFF",fg="#333333",activebackground="#FFFFFF",selectcolor="#D2B48C").grid(row=0,column=2,sticky="w",padx=15,pady=5)

#movement work- radio button
tk.Radiobutton(service_frame,text="Small work in the movement", variable=service_var,value="Small work in the movement",command=service_changed,
bg="#FFFFFF",fg="#333333",activebackground="#FFFFFF",selectcolor="#D2B48C").grid(row=0,column=3,sticky="w",padx=15,pady=5)

#link adjustments
adjustment_section = tk.Frame(service_section,bg="#FFFFFF")
adjustment_label = tk.Label(adjustment_section,text="Link Adjustment:",font=("Arial", 11, "bold"),bg="#FFFFFF",fg="#8B6F47")
adjustment_label.grid(row=0,column=0,sticky="w",padx=(5, 15))

adjustment_frame = tk.Frame(adjustment_section,bg="#FFFFFF")
adjustment_frame.grid(row=0,column=1,sticky="w",pady=5)

adjustment_type_combo = ttk.Combobox(adjustment_frame,textvariable=adjustment_type_var,width=12,state="readonly",values=["Added","Removed"])
adjustment_type_combo.pack(side="left",padx=(0, 10))

adjustment_number_entry = tk.Entry(adjustment_frame,width=10,bg="#FFFFFF",relief="solid",bd=1)
adjustment_number_entry.pack(side="left")

# Hiding adjustment controls initially
adjustment_section.pack_forget()

#quoted price section:
quoted_price_section = tk.Frame(service_section,bg="#FFFFFF")
quoted_price_label = tk.Label(quoted_price_section,text="Quoted Price (SAR):", font=("Arial", 11, "bold"),bg="#FFFFFF",fg="#8B6F47")
quoted_price_label.grid(row=0,column=0,sticky="w", padx=(5, 15),pady=5)
quoted_price_entry = tk.Entry(quoted_price_section,textvariable=quoted_price_var, width=40,bg="#FFFFFF",relief="solid",bd=1)
quoted_price_entry.grid(row=0,column=1,sticky="w",pady=5)

# Hiding
quoted_price_section.pack_forget()

#Button func
button_frame = tk.Frame(root,bg="#F8F5F0")
button_frame.pack(pady=30)

#save button
save_button = tk.Button(button_frame,text="SAVE",width=15,height=2,command=save_customer,bg="#8B6F47",fg="white",
activebackground="#6F5638",activeforeground="white",relief="flat",font=("Arial", 10, "bold"))
save_button.grid(row=0,column=0,padx=10)

#clear button
clear_button = tk.Button(button_frame,text="CLEAR",width=15,height=2,command=clear_form,bg="#D2B48C",fg="#333333",
activebackground="#C8A27A",relief="flat",font=("Arial", 10, "bold"))
clear_button.grid(row=0,column=1,padx=10)

#close button
close_button = tk.Button(button_frame,text="CLOSE",width=15,height=2,command=close_application,bg="#F8F5F0",fg="#8B6F47",activebackground="#E8DED0",
relief="solid",bd=1,font=("Arial", 10, "bold"))

close_button.grid(row=0,column=2,padx=10)

root.protocol("WM_DELETE_WINDOW",close_application)

logging.info("All GUI components initialized.")
logging.info("Starting Tkinter main loop.")

model_entry.focus()

root.mainloop()

