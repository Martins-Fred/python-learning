"""
ECS780P - Week 1 lab
====================

This is a Python program. Run it:

    python lab1.py

It runs right now, before you have written anything - it just gives the wrong
answers. Your job is to fix three operations so that it gives the right ones.

Each operation looks like this:

    def make_username(raw_name):
        result = ...
        return result

You write ONE line: the one that starts `result =`. Leave the other two alone.
They belong to the machine, not to you: `def ...` is how a test hands you the
input (already attached to the name `raw_name`), and `return result` is how it
collects your answer. We explain them properly later in the semester. Today 
they are the frame; you paint the picture.

`...` is a real Python object called Ellipsis. It means "to be continued".

When you think an operation is right, check it:

    python test_lab1.py

That file starts empty. You write the tests - see the notes inside it.

Everything you need was in Monday's lecture. 

Submit `lab1.py` by Friday 12:00.
"""


def make_username(raw_name):
    """Turn a name, as typed into a sign-up form, into a username.

    Rules:
      * whitespace at the ends is removed
      * any run of whitespace between words - spaces, tabs, newlines, any
        amount - becomes exactly one underscore
      * letters are case-folded, not just lowercased: 'Straße' -> 'strasse'
      * nothing else changes - accents and non-Latin letters stay as they are

        "  Ana   María  "   ->  "ana_maría"
        "Ana\\tMaría\\n"     ->  "ana_maría"      (a tab and a newline)
        "Straße"            ->  "strasse"
        ""                  ->  ""

    """
    result = "_".join(raw_name.split()).casefold()
    return result


def mask_card(card_number):
    """Hide all but the last four digits of a card number.

    The number may arrive with spaces or hyphens between groups of digits,
    and with spaces at the ends. Separators are dropped, and every digit
    except the last four becomes '*'. Assume between 4 and 19 digits.

        "4111 1111 1111 1234"   ->  "************1234"
        "4111-1111-1111-1234"   ->  "************1234"
        "3782 822463 10005"     ->  "***********0005"     (15 digits, 11 stars)
        "1234"                  ->  "1234"

    """
    result = "*" * (len(card_number.replace(" ", "").replace("-", "")) - 4) + card_number.replace(" ", "").replace("-", "")[-4:]
    return result


def format_pence(pence):
    """Turn a whole number of pence into a price in pounds, as text.

    `pence` is a non-negative integer. The result always has a pound sign,
    exactly two digits after the point, and commas separating thousands.

        805       ->  "£8.05"
        7         ->  "£0.07"
        1000      ->  "£10.00"
        123456    ->  "£1,234.56"
        0         ->  "£0.00"

    """
    result = f"£{pence // 100:,}.{pence % 100:02d}"
    return result


# -----------------------------------------------------------------------------
# Below here runs only when you do `python lab1.py`. Leave it alone.
# -----------------------------------------------------------------------------

if __name__ == "__main__":
    print(f"{make_username('  Ana   María  ') = }")
    print(f"{mask_card('4111 1111 1111 1234') = }")
    print(f"{format_pence(123456) = }")
