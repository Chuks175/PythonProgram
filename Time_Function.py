def display_time(seconds: int, format: str) -> None:
    hours = seconds // 3600
    rem = seconds % 3600
    mins = rem // 60
    secs = rem % 60

    hours = hours % 24
    ending = ""
    if format == "24-hr":
        pass
    elif format == "12-hr":
        if hours >= 12:
            ending = "pm"
        else:
            ending = "am"
        hours = hours % 12
    else:
        print("Invalid format specified")
        return

    print(f"{hours:02}:{mins:02}:{secs:02}{ending}")


display_time(43200, "12-hr")