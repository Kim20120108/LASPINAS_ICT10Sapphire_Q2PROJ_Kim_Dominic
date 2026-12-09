
from pyscript import document


club_members = [
    "Jane Doe",
    "John Doe",
    "Yohan Kim",
    "Joshery Pogoy",
    "Arturo Santos",
    "Vivian Carabot",
    "Jadenne Saquido",
    "Genesis Aquino",
    "John Alcachupas",
    "Milrae Simbajon",
    "Steve Urkel"
]


def candidate_checker(e):
    f_name = document.getElementById('first_name').value.strip()
    l_name = document.getElementById('last_name').value.strip()
    candidate = f_name + ' ' + l_name

    member_checker = any(
        candidate.lower() == member.lower()
        for member in club_members
    )

    messages = (
        f'Sorry {candidate}, your name is not on the list.',
        f'Congratulations {candidate}! You are now part of the ICT club.'
    )

    document.getElementById('result').innerHTML = messages[member_checker]


def result_checker(e):
    f_name = document.getElementById('first_name').value.strip()
    l_name = document.getElementById('last_name').value.strip()

    if not f_name or not l_name:
        document.getElementById('output').innerHTML = "Please enter both names."
        return

    new_member = f_name + " " + l_name

    if any(new_member.lower() == member.lower() for member in club_members):
        document.getElementById('output').innerHTML = "This member is already on the list."
        return

    club_members.append(new_member)

    members_list = "<br>".join(sorted(club_members, key=str.lower))

    document.getElementById('output').innerHTML = (
        f"All members:<br>{members_list}"
        f"<br><br>Total members: {len(club_members)}"
    )


non_metals = {
    "H": ("Hydrogen", 1, 1.008),
    "C": ("Carbon", 6, 12.011),
    "N": ("Nitrogen", 7, 14.007),
    "O": ("Oxygen", 8, 15.999),
    "P": ("Phosphorus", 15, 30.974),
    "S": ("Sulfur", 16, 32.06),
    "Se": ("Selenium", 34, 78.971),
    "F": ("Fluorine", 9, 18.998),
    "Cl": ("Chlorine", 17, 35.45),
    "Br": ("Bromine", 35, 79.904),
    "I": ("Iodine", 53, 126.904),
    "At": ("Astatine", 85, 210),
    "Ts": ("Tennessine", 117, 294),
    "He": ("Helium", 2, 4.0026),
    "Ne": ("Neon", 10, 20.180),
    "Ar": ("Argon", 18, 39.948),
    "Kr": ("Krypton", 36, 83.798),
    "Xe": ("Xenon", 54, 131.293),
    "Rn": ("Radon", 86, 222),
    "Og": ("Oganesson", 118, 294)
}


def element_checker(e):
    element1 = document.getElementById('element_name').value.strip().title()

    result = non_metals.get(
        element1,
        ("Element not found", "-", "-")
    )

    document.getElementById('result').innerHTML = f"""
    <b>Symbol:</b> {element1}<br>
    <b>Element:</b> {result[0]}<br>
    <b>Atomic Number:</b> {result[1]}<br>
    <b>Atomic Mass:</b> {result[2]}
    """
