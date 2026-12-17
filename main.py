import os

TEXT = "Grandma, I'm an influencer: companies pay me to hold their soap in my bathroom and act like it changed my whole life."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)

if __name__ == "__main__":
    main()
