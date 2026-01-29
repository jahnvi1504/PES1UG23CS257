from locust import task, between, FastHttpUser

class EventsUser(FastHttpUser):
    # Standard wait time between tasks as per lab requirements [cite: 449]
    wait_time = between(1, 2)

    @task
    def view_events(self):
        # Using the 'name' parameter groups all requests under one entry in the 
        # Locust dashboard, making SS7 and SS9 easier to read[cite: 246, 251].
        self.client.get("/events?user=locust_user", name="/events")