class MemoryManager:
    def __init__(self):
        self.current_topic = None
        self.previous_topic = None
        self.topic_history = []

    def update_topic(self, topic):
        if self.current_topic != topic:
            self.previous_topic = self.current_topic
            self.current_topic = topic
            self.topic_history.append(topic)

    def get_memory(self):
        return {
            "current_topic": self.current_topic,
            "previous_topic": self.previous_topic,
            "history": self.topic_history
        }