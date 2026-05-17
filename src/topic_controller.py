from src.memory_manager import MemoryManager
from src.utils import detect_topic

class TopicSwitchController:
    def __init__(self):
        self.memory = MemoryManager()

    def process_input(self, user_input):
        detected_topic = detect_topic(user_input)

        old_topic = self.memory.current_topic

        self.memory.update_topic(detected_topic)

        if old_topic is None:
            response = f"Starting conversation with topic: {detected_topic}"

        elif old_topic != detected_topic:
            response = (
                f"Switching topic from "
                f"{old_topic} to {detected_topic}"
            )

        else:
            response = f"Continuing topic: {detected_topic}"

        return {
            "response": response,
            "memory": self.memory.get_memory()
        }