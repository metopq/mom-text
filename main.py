"""Mom Text: first message, maximum maternal broadcasting power."""
import os

# Every button was pressed with love and absolutely no fear.
HELLO = "HELLO MY CHILD, IT IS MOTHER ON THE INTERNET MACHINE."
NEWS = "I FOUND THE EMOJI KEYBOARD AND THE SOUP IS READY"
SIGNOFF = "CALL WHEN YOU SEE THIS - WHY IS IT IN A GREEN BUBBLE?"

def build_mom_text():
    """Stack hello, soup news, and the green-bubble mystery."""
    return " ".join((HELLO, NEWS, SIGNOFF))


def deliver_mom_text():
    """Write Mom's debut broadcast to the entry file."""
    line = build_mom_text()
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(line + "\n")
    print(line)


if __name__ == "__main__":
    deliver_mom_text()
# Final note: soup waits for no notification setting.
