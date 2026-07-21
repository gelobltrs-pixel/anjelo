def check_fast_lane(minutes_left, items, teacher_pass, cafeteria_open):
    if not cafeteria_open:
        return "Cafeteria closed"
    elif teacher_pass:
        return "Fast lane approved"
    elif minutes_left < 10 and items <= 3:
        return "Fast lane approved"
    else:
        return "Use regular line"