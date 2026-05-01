
from ..data_processor import get_status_summary

def test_summary():
    result = get_status_summary()
    print("Test Summary:", result)

if __name__ == "__main__":
    test_summary()