from src.topic_controller import TopicSwitchController

controller = TopicSwitchController()

inputs = [
    "I love cricket",
    "Python coding is fun",
    "Tell me about movies",
    "I have exams tomorrow",
    "Football match today"
]

for text in inputs:
    result = controller.process_input(text)
    print(result)