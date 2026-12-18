import json
import os

from event import Event


class Manager_Calendar:
    def __init__(self):
        self.events = []
        self.calendar_file = "Gisma Calendar.json"

    def add_event(self, event):
        self.events.append(event)
        print("Event added successfully.")

    def remove_event(self, event_title):
        for event in self.events:
            if event.title == event_title:
                self.events.remove(event)
                print("Event removed successfully.")
                return
        print("Event not found.")

    def view_events(self):
        if not self.events:
            print("No events found.")
            return

        for event in self.events:
            event.display_event()

    def find_event(self, search_date):
        found = False
        for event in self.events:
            if event.date == search_date:
                event.display_event()
                found = True

        if not found:
            print("No events found on this date.")

    def save_events(self, filename="Gisma Calendar.json"):
        data = []

        for event in self.events:
            data.append(event.get_event_details())

        try:
            with open(filename, "w") as file:
                json.dump(data, file, indent=4)

            print("Events saved successfully!")
        except (OSError, KeyError) as error:
            print(f"Error saving events: {error}")

    def load_events(self, filename="Gisma Calendar.json"):
        if not os.path.exists(filename):
            print("No saved events found.")
            return

        try:
            with open(filename, "r") as file:
                data = json.load(file)

            for event_data in data:
                event = Event(
                    event_data["event_title"],
                    event_data["event_date"],
                    event_data["event_time"],
                    event_data["event_type"],
                    event_data["description"]
                )
                self.events.append(event)

            print("Events loaded successfully!")
        except (OSError, KeyError, json.JSONDecodeError) as error:
            print(f"Error loading events: {error}")

