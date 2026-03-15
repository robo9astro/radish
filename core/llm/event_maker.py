class EventMaker:
    def make_event(self, type, content, origin):
        return{
            "type": type,
            "content": content,
            "origin": origin
        }