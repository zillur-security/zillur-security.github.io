def analyze_cookie(header):
    parts = [part.strip() for part in header.split(";")]

    name = parts[0].split("=", 1)[0]

    attributes = {
        part.split("=", 1)[0].lower()
        for part in parts[1:]
    }

    print("\n=== Cookie Security Analysis ===")
    print("Cookie Name:", name)

    print(
        "HttpOnly:",
        "Present" if "httponly" in attributes else "Absent"
    )

    print(
        "Secure:",
        "Present" if "secure" in attributes else "Absent"
    )

    same_site = next(
        (
            part.split("=", 1)[1]
            for part in parts[1:]
            if part.lower().startswith("samesite=")
        ),
        "Not specified"
    )

    print("SameSite:", same_site)

    print(
        "Path:",
        "Present" if "path" in attributes else "Absent"
    )


if __name__ == "__main__":
    sample_cookie = (
        "demo_session=REDACTED; "
        "HttpOnly; Secure; SameSite=Lax; Path=/"
    )

    analyze_cookie(sample_cookie)
