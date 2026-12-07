from validators import is_valid_isbn, is_valid_title, is_valid_copies

print(is_valid_isbn("978-0-13-110362-7"))  # True
print(is_valid_isbn("123"))                # False
print(is_valid_title("   "))               # False
print(is_valid_copies(0))                  # False
print(is_valid_copies(5))                  # True