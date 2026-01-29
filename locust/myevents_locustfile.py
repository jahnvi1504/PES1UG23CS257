from locust import task, between, FastHttpUser

class MyEventsUser(FastHttpUser):
    # Standard wait time as per lab requirements [cite: 213]
    wait_time = between(1, 2)

    @task
    def view_my_events(self):
        # Using 'name' groups all requests into one row in the Locust UI [cite: 251]
        # This makes SS8 and SS9 much cleaner to read.
        self.client.get("/my-events?user=locust_user", name="/my-events")