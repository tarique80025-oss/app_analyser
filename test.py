
def validate_score(score):
    try:
        val = float(score)

        if 0.0 <= val <= 100.0:
            return True, val

        return False, 0.0

    except (ValueError, TypeError):
        return False, 0.0


print("TC01:", validate_score(92.5))
print("TC02:", validate_score(-15.0))
print("TC03:", validate_score('absent'))
