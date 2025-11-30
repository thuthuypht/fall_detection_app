from owlready2 import get_ontology, sync_reasoner

class OntologyReasoner:
    def __init__(self, owl_file_path):
        self.onto = get_ontology(owl_file_path).load()

    def run_reasoner(self):
        with self.onto:
            sync_reasoner()
        return self.extract_fall_events()

    def extract_fall_events(self):
        events = []
        for instance in self.onto.individuals():
            if 'FallEvent' in instance.is_a:
                events.append(instance)
        return events
