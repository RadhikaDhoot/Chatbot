from chatbot import conversate
from database import close

if __name__ == "__main__":
    try:
        conversate()
    finally:
        close()
