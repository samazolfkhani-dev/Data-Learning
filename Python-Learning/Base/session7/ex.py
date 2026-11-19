# Ex1 -----------------------------------------
emails = [
    " Alice@Gmail.com ",
    "BOB@yahoo.com",
    "charlie@gmail.com ",
    "invalid-email",
    " David@Outlook.com "
]
cleared_email = []
for email in emails :
    email = email.strip().lower()
    cleared_email.append(email)

for email in cleared_email :
    if email.count("@") == 1 :
        part1 , sep , part2 = email.partition("@")
        if part1 == None or part2 == None :
            cleared_email.remove(email)

    else :
        cleared_email.remove(email)
print(cleared_email)

domain_dict = {}
for email in cleared_email :
    part1 , sep , part2 = email.partition("@")
    if part2 in domain_dict:
        domain_dict[part2] = domain_dict.get(part2) + 1
    else :
        domain_dict[part2] = 1
print(domain_dict)


# Ex2 -----------------------------------------
text = """
Python is powerful.
Python is easy to learn.
Learning Python is useful.
"""
text = text.lower()
text = text.strip()
text = text.replace(".", "")
text = text.split()

print(text)

word_dict = {}
for word in text :
    if word in word_dict :
        word_dict[word] = word_dict.get(word) + 1
    else :
        word_dict[word] = 1

max_word = None
max_count = 0
for word , count in word_dict.items() :
    if count > max_count :
        max_count = count
        max_word = word
print(f"{max_word} -> {max_count}")

# Ex3 -------------------------------------------------
names = [
    "  ALICE SMITH ",
    "bob jones",
    "CHARLIE BROWN  ",
    "  David Miller"
]
normalizing = []
for name in names :
    name = name.split()
    name = " ".join(name)
    normalizing.append(name.strip().title())

print(normalizing)

# Ex4 --------------------------------------------------
records = [
    " C001 , Alice Smith , ALICE@GMAIL.COM , 25 ",
    "C002,Bob Jones,bob@yahoo.com,30",
    " C003 , CHARLIE BROWN , charlie@gmail.com , 22 ",
    "C004, David Miller , INVALID_EMAIL , 28"
]
invalid_list= []
valid_list = []
for r in records :
    valid_dict = {}
    invalid_dict = {}
    r0 , r1 , r2 , r3 = r.split(",")
    if r2.strip().count("@") == 1:
        valid_dict["customer_id"] = r0.strip()
        valid_dict["name"] = r1.strip().title()
        valid_dict["email"] = r2.strip()
        valid_dict["age"] = int(r3.strip())
        valid_list.append(valid_dict)
    else :
        invalid_dict["customer_id"] = r0.strip()
        invalid_dict["name"] = r1.strip().lower()
        invalid_dict["email"] = r2.strip()
        invalid_dict["age"] = int(r3.strip())
        invalid_list.append(invalid_dict)

print(valid_list)
print(invalid_list)