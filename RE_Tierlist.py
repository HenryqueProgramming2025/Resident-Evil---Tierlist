def line():
    bold = "\033[1m"
    reset = "\033[0m"
    red = "\033[91m"
    print(f"{red}{bold}-={reset}" * 25)

def exp():
    print(f"""\n{BOLD}1. User Will Enter a RE Game.
2. User Can Enter As Many Games As He Wants!
3. Put It As An Acronym, For EX: RE2R, RE4R, RE6.
4. After, Insert a Category: S, A, B, C Or D.
5. Each RE Will Be Sent To Its Category.
6. Show Us Your Taste!""")

BOLD = "\033[1m"
RESET = "\033[0m"

line()
title = "Resident Evil Games - Tier List".center(50).upper()
title2 = "Explaining The Exercise".center(50)
title3 = "Time To Enter Some Data, Stranger!".center(50).upper()
print(f"{BOLD}{title}{RESET}")
line()
print(f"{BOLD}{title2}{RESET}")
exp()
line()
print(f"{BOLD}{title3}{RESET}")

tiers = ["s", "a", "b", "c", "d"]
s = []
a = []
b = []
c = []
d = []

games_qtt = int(input(f"\n{BOLD}How Many Games You Want To Insert?: {RESET}"))

for game in range(games_qtt):
    re_game = input(f"\n{BOLD}Enter a RE Game: {RESET}")
    tier = input(f"{BOLD}Enter With Its Tier: {RESET}").lower()

    if not "RE" in re_game:
        print(f"{BOLD}You Must Insert a >>>RE<<< Game!")
        continue
    elif tier not in tiers:
        print(f"Tier {tier} Is Invalid, Pal!")
        continue
    else:
        if tier == "s":
            s.append(re_game)
            print(f"{BOLD}{re_game} Has Been Inserted On Tier {tier}!")
        elif tier == "a":
            a.append(re_game)
            print(f"{BOLD}{re_game} Has Been Inserted On Tier {tier}!")
        elif tier == "b":
            b.append(re_game)
            print(f"{BOLD}{re_game} Has Been Inserted On Tier {tier}!")
        elif tier == "c":
            c.append(re_game)
            print(f"{BOLD}{re_game} Has Been Inserted On Tier {tier}")
        elif tier == "d":
            d.append(re_game)
        else:
            print(f"{BOLD}Tier {tier} Is Invalid, Pal!")
            break

print(f"""{BOLD}\n--- TIER LIST RESULTS---
TIER S: {', '.join(s) if s else 'Empty'}
TIER A: {', '.join(a) if a else 'Empty'}
TIER B: {', '.join(b) if b else 'Empty'}
TIER C: {', '.join(c) if c else 'Empty'}
TIER D: {', '.join(d) if d else 'Empty'}{RESET}""")


