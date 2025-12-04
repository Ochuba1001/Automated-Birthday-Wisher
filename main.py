import datetime as dt
import smtplib
import random
import pandas

def dash():
    space = ("-"*200)
    print(space)

Start_up = "Welcome to the automated birthday wisher!".upper()
First_line = "Kindly be informed that the only allowed user email is gmail.com".upper()
print(Start_up)
dash()
print(First_line)
dash()
user_email = input("Enter your email address: \n")
user_password = input("Enter your password: \n")


# ---------------------- Check Today's date -------------------- #
now = dt.datetime.now()
today = now.today()
birthdate = (today.month, today.day)

# ------------------ Use Panda to read the birthday csv and create dictionary comprehension -------------- #

data = pandas.read_csv("birthdays.csv")
birthday_dict = {(data_row["month"],data_row["day"]): data_row for (index, data_row) in data.iterrows() }
if birthdate in birthday_dict:
    celebrant = birthday_dict[birthdate]
    file = f"letter_list/letter_{random.randint(1,3)}.txt"
    # to get the letters, ensure it's  in a file
    with open(file) as letter_file:
        content = letter_file.read()
        content = content.replace("[NAME]",celebrant["name"])

# ---------------- Send Birthday Message --------------- #

with smtplib.SMTP("smtp.gmail.com") as connection:
    connection.starttls()
    connection.login(user_email, user_password)
    connection.sendmail(from_addr=user_email,
                        to_addrs=celebrant["email"],
                        msg = f"Subject: Happy Birthday {celebrant["name"]}!\n\n{content}"
                        )
