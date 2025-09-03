import time

def printLyrics():
    lines = [
        ("Xanny bars, suicide door, brand new bag", 3.19),
        ("College girls give a nigga head in my Rafs", 2.98),
        ("Rockstar life, so much money it'll make you laugh, hey", 3.5),
        ("These bitches, they hate, and you can't miss what you never had, hey, hey", 3.58),
        ("Off the juice, codeine got me trippin'", 3.17),
        ("Copped the coupe, woke up, roof is missin'", 3.32),
        ("Ice, lemonade, my neck was drippin'", 3.38),
        ("Ice, lemonade, my neck was drippin'", 3.63),
        ("Addy boys, got some sixties in my bag", 3.84),
        ("Lips sealed, I ain't pillow talkin', I'm no rat", 3.02),
        ("In my earlobe, got two karats, VVS", 3.30),
        ("Got a penthouse near Rodeo off of stress", 3.37),
        ("All this money, when I grew up, I had nothing", 3.12),
        ("Filled with backstabbers, my old life was disgusting", 3.89),
        ("Can't believe it, gotta thank God that I'm livin' comfortably", 3.08),
        ("Gettin' checks, I don't believe her, she say she done with me", 3.45),
    ]
    for line, delay in lines:
        print(line, flush=True)
        time.sleep(delay)

        # ...existing code...

if __name__ == "__main__":
    printLyrics()