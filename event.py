class Event:
       def __init__(self, event_title, event_date, event_time,
                 event_type, description):
        self.title = event_title
        self.date = event_date
        self.time = event_time
        self.type = event_type
        self.description = description
        
        def display_event(self):
            print("Event Details:")
            print("Title:", self.title)
            print("Date:", self.date)
            print("Time:", self.time)
            print("Type:", self.type)
            print("Description:", self.description)
        
        def update_event(self, new_title, new_description):
            self.title = new_title
            self.description = new_description
        
        def change_date(self, new_date):
            self.date = new_date
        
        def get_event_details(self):
            return {
            "event_title": self.title,
            "event_date": self.date,
            "event_time": self.time,
            "event_type": self.type,
            "description": self.description
        }
