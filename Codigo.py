
class Node:
    def __init__(self, name):
        self.name = name
        self.clock = 0

    def internal_event(self):
        self.clock += 1
        print(f"[{self.name}] Evento interno -> Clock = {self.clock}")

    def send(self, receiver, msg):
        self.clock += 1
        timestamp = self.clock
        print(f"[{self.name}] Enviando '{msg}' para {receiver.name} (t={timestamp})")
        receiver.receive(self, msg, timestamp)

    def receive(self, sender, msg, timestamp):
        print(f"[{self.name}] Recebeu '{msg}' de {sender.name} (t_origem={timestamp})")
        self.clock = max(self.clock, timestamp) + 1
        print(f"[{self.name}] Clock ajustado -> {self.clock}")


# Simulação
if __name__ == "__main__":
    A = Node("A")
    B = Node("B")
    C = Node("C")

    print("\n--- Simulação com Relógios de Lamport ---\n")

    A.internal_event()
    B.send(C, "Olá C")
    C.internal_event()
    A.send(B, "Status?")
    C.send(A, "Ack")

    print(f"\nClocks finais: A={A.clock}, B={B.clock}, C={C.clock}")
