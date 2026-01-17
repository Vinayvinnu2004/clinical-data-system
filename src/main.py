
import csv

from src.database import create_table, insert_participant, fetch_by_trial, clear_participants
from src.validator import validate_participant
  


def main():
    create_table()
    clear_participants()
    file_path = "data/participants.csv"
    with open(file_path, mode="r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            is_valid, result = validate_participant(row)

            if is_valid:
                insert_participant(row)
                print("Inserted:", row)
            else:
                print("Invalid record:", row)
                print("Errors:", result)

    print("\nParticipants for trial T1001:")
    records = fetch_by_trial("T1001")

    for record in records:
        print(record)

if __name__ == "__main__":
    main()