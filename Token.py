class TokenRing:

    def __init__(self, num_nodes):

        self.num_nodes = num_nodes
        self.nodes = [None] * num_nodes

    def set_node(self, node_id, data):

        self.nodes[node_id] = data

    def run(self):

        token = True
        current_node = 0

        for _ in range(self.num_nodes):

            if token:

                print(f"\nNode {current_node} received token")

                print(f"Node {current_node} processing data: "
                      f"{self.nodes[current_node]}")

                print(f"Node {current_node} exiting critical section")

                next_node = (current_node + 1) % self.num_nodes

                print(f"Token passed to Node {next_node}")

                current_node = next_node


# Create token ring
token_ring = TokenRing(4)

# Add node data
token_ring.set_node(0, "Data 1")
token_ring.set_node(1, "Data 2")
token_ring.set_node(2, "Data 3")
token_ring.set_node(3, "Data 4")

# Run algorithm
token_ring.run()


        # OUTPUT -> 
# Node 0 received token
# Node 0 processing data: Data 1
# Node 0 exiting critical section
# Token passed to Node 1

# Node 1 received token
# Node 1 processing data: Data 2
# Node 1 exiting critical section
# Token passed to Node 2