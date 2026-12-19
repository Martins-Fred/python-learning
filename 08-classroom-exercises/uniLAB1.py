 from unittest import result

"""Turn a whole number of pence into a price in pounds, as text.

    `pence` is a non-negative integer. The result always has a pound sign,
    exactly two digits after the point, and commas separating thousands.

        805       ->  "£8.05"
        7         ->  "£0.07"
        1000      ->  "£10.00"
        123456    ->  "£1,234.56"
        0         ->  "£0.00"

    """

def format_pence(pence):
    result = f"£{pence // 100:,}.{pence % 100:02d}"
    return result

"""Hide all but the last four digits of a card number.

    The number may arrive with spaces or hyphens between groups of digits,
    and with spaces at the ends. Separators are dropped, and every digit
    except the last four becomes '*'. Assume between 4 and 19 digits.

        "4111 1111 1111 1234"   ->  "************1234"
        "4111-1111-1111-1234"   ->  "************1234"
        "3782 822463 10005"     ->  "***********0005"     (15 digits, 11 stars)
        "1234"                  ->  "1234"

    """

def mask_card(card_number):
    result = card_number.strip().replace(" ", "").replace("-", "")
    return result 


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
def make_username(raw_name):
    result = raw_name.strip().casefold().replace(" ", "_").replace("\t", "_").replace("\n", "_")
    return result