
"""
AI UML DIAGRAM GENERATOR
Internship Task ID: AI-PR-008

Features:
1. Class Diagram
2. Use Case Diagram
3. Sequence Diagram
4. UML Report Generation

Libraries:
pip install networkx matplotlib
"""

import re
import networkx as nx
import matplotlib.pyplot as plt

from matplotlib.patches import FancyBboxPatch, Ellipse


# ==========================================
# 1. BASIC NLP PROCESSING
# ==========================================

STOP_WORDS = {
    "a", "an", "the", "is", "are", "was", "were",
    "be", "been", "being", "and", "or", "but",
    "of", "to", "in", "on", "for", "with", "by",
    "this", "that", "these", "those", "it", "as",
    "at", "from", "into", "their", "they", "them",
    "we", "our", "you", "your", "can", "will",
    "should", "would", "could", "has", "have",
    "had", "do", "does", "did"
}


def tokenize(text):
    return re.findall(r"[A-Za-z0-9_]+", text)


def clean_name(name):
    name = re.sub(
        r"\b(classes|class|entities|entity)\b",
        "",
        name,
        flags=re.IGNORECASE
    )

    return name.strip(" ,.;:-").title()


# ==========================================
# 2. UML DIAGRAM GENERATOR
# ==========================================

class UMLDiagramGenerator:

    def __init__(self):

        self.classes = {}
        self.relationships = []

        self.actors = []
        self.use_cases = []

        self.sequence_flows = []
        self.participants = []

    # ======================================
    # 3. TEXT PREPROCESSING
    # ======================================

    def preprocess_text(self, text):

        words = tokenize(text.lower())

        return [
            word for word in words
            if word not in STOP_WORDS and len(word) > 2
        ]

    # ======================================
    # 4. CLASS EXTRACTION
    # ======================================

    def extract_classes(self, description):

        patterns = [
            r"with\s+(.+?)\s+classes\b",
            r"classes\s+(?:include|are|such as|:)\s+(.+?)(?:\.|$)"
        ]

        for pattern in patterns:

            match = re.search(
                pattern,
                description,
                re.IGNORECASE
            )

            if match:

                names = re.split(
                    r",|\band\b",
                    match.group(1),
                    flags=re.IGNORECASE
                )

                class_names = []

                for name in names:

                    cleaned = clean_name(name)

                    if cleaned and cleaned not in class_names:
                        class_names.append(cleaned)

                if class_names:
                    return class_names

        common_entities = [
            "User", "Admin", "Customer", "Product",
            "Order", "Payment", "Cart", "Employee",
            "Student", "Teacher", "Book", "Library",
            "Patient", "Doctor", "Appointment"
        ]

        found = []

        for entity in common_entities:

            if re.search(
                r"\b" + re.escape(entity) + r"s?\b",
                description,
                re.IGNORECASE
            ):
                found.append(entity)

        return found

    # ======================================
    # 5. RELATIONSHIP DETECTION
    # ======================================

    def detect_relationships(self, description):

        relationships = []

        class_set = set(self.classes.keys())

        common_relations = [
            ("User", "Cart", "Association"),
            ("Cart", "Product", "Association"),
            ("User", "Order", "Association"),
            ("Order", "Payment", "Association"),
            ("Admin", "Product", "Association"),
            ("Admin", "Order", "Association")
        ]

        for source, target, relation_type in common_relations:

            if source in class_set and target in class_set:

                relationships.append({
                    "from": source,
                    "to": target,
                    "type": relation_type
                })

        for source in self.classes:

            for target in self.classes:

                if source == target:
                    continue

                pattern = (
                    r"\b" + re.escape(source) +
                    r"\b.{0,40}\b(?:has|contains|manages|owns)\b.{0,30}\b" +
                    re.escape(target) + r"\b"
                )

                if re.search(pattern, description, re.IGNORECASE):

                    relation = {
                        "from": source,
                        "to": target,
                        "type": "Association"
                    }

                    if relation not in relationships:
                        relationships.append(relation)

        return relationships

    # ======================================
    # 6. CLASS DIAGRAM GENERATION
    # ======================================

    def generate_class_diagram(self, description):

        class_names = self.extract_classes(description)

        self.classes = {}

        for name in class_names:

            self.classes[name] = {
                "attributes": ["id", "name"],
                "methods": [
                    "get_id()",
                    "get_name()",
                    "set_name()"
                ]
            }

        self.relationships = self.detect_relationships(
            description
        )

        return self.classes

    # ======================================
    # 7. USE CASE DIAGRAM GENERATION
    # ======================================

    def generate_use_case_diagram(self, description):

        actor_keywords = [
            "User", "Admin", "Customer",
            "Employee", "Manager", "Student",
            "Teacher", "Doctor", "Patient",
            "Librarian", "Staff"
        ]

        action_keywords = [
            "register", "login", "search",
            "view", "create", "update",
            "delete", "manage", "generate",
            "report", "export", "add",
            "remove", "borrow", "return",
            "book", "enroll", "pay",
            "verify", "place", "make"
        ]

        self.actors = []

        for actor in actor_keywords:

            # Detect singular and plural actor names.
            pattern = r"\b" + re.escape(actor) + r"s?\b"

            if re.search(
                pattern,
                description,
                re.IGNORECASE
            ):
                self.actors.append(actor)

        self.use_cases = []

        for action in action_keywords:

            pattern = r"\b" + re.escape(action) + r"\w*\b"

            if re.search(
                pattern,
                description,
                re.IGNORECASE
            ):
                self.use_cases.append(
                    action.replace("_", " ").title()
                )

        if not self.actors:
            self.actors = ["User"]

        if not self.use_cases:
            self.use_cases = [
                "Login",
                "View Data",
                "Generate Report"
            ]

        return {
            "actors": self.actors,
            "use_cases": self.use_cases
        }

    # ======================================
    # 8. SEQUENCE DIAGRAM GENERATION
    # ======================================

    def generate_sequence_diagram(self, description):

        text = description.lower()

        self.participants = [
            "User",
            "System",
            "Database"
        ]

        if "login" in text or "log in" in text:

            flows = [
                ("User", "System", "login()"),
                ("System", "Database", "validateCredentials()"),
                ("Database", "System", "returnResult()"),
                ("System", "User", "displayResult()")
            ]

        elif "order" in text or "payment" in text:

            flows = [
                ("User", "System", "placeOrder()"),
                ("System", "Database", "saveOrder()"),
                ("Database", "System", "returnOrderStatus()"),
                ("System", "User", "sendConfirmation()")
            ]

        elif "book" in text or "appointment" in text:

            flows = [
                ("User", "System", "requestBooking()"),
                ("System", "Database", "checkAvailability()"),
                ("Database", "System", "returnAvailability()"),
                ("System", "User", "showBookingResult()")
            ]

        else:

            flows = [
                ("User", "System", "sendRequest()"),
                ("System", "Database", "processRequest()"),
                ("Database", "System", "returnData()"),
                ("System", "User", "displayResult()")
            ]

        self.sequence_flows = flows

        return {
            "participants": self.participants,
            "flows": self.sequence_flows
        }

    # ======================================
    # 9. CLASS DIAGRAM VISUALIZATION
    # ======================================

    def visualize_class_diagram(self):

        fig, ax = plt.subplots(figsize=(14, 9))

        graph = nx.DiGraph()

        graph.add_nodes_from(self.classes.keys())

        for relation in self.relationships:

            graph.add_edge(
                relation["from"],
                relation["to"],
                label=relation["type"]
            )

        if not self.classes:

            ax.text(
                0.5, 0.5,
                "No classes detected",
                ha="center",
                va="center"
            )

        else:

            if len(self.classes) <= 6:
                positions = nx.circular_layout(graph)
            else:
                positions = nx.spring_layout(
                    graph,
                    seed=42,
                    k=1.8,
                    iterations=100
                )

            nx.draw_networkx_edges(
                graph,
                positions,
                ax=ax,
                arrows=True,
                arrowsize=20,
                width=1.5,
                edge_color="gray",
                connectionstyle="arc3,rad=0.12"
            )

            for class_name, position in positions.items():

                x, y = position

                details = self.classes[class_name]

                attributes = "\n".join(
                    details["attributes"]
                )

                methods = "\n".join(
                    details["methods"]
                )

                label = (
                    f"{class_name}\n"
                    f"--------------------\n"
                    f"{attributes}\n"
                    f"--------------------\n"
                    f"{methods}"
                )

                box = FancyBboxPatch(
                    (x - 0.18, y - 0.15),
                    0.36,
                    0.30,
                    boxstyle="round,pad=0.015",
                    facecolor="lightblue",
                    edgecolor="black",
                    linewidth=1.5,
                    zorder=2
                )

                ax.add_patch(box)

                ax.text(
                    x, y, label,
                    ha="center",
                    va="center",
                    fontsize=7,
                    zorder=3
                )

            edge_labels = nx.get_edge_attributes(
                graph, "label"
            )

            nx.draw_networkx_edge_labels(
                graph,
                positions,
                edge_labels=edge_labels,
                font_size=7,
                ax=ax
            )

        ax.set_title(
            "AI Generated UML Class Diagram",
            fontsize=16,
            fontweight="bold"
        )

        ax.axis("off")
        fig.tight_layout()

        return fig

    # ======================================
    # 10. USE CASE DIAGRAM VISUALIZATION
    # ======================================

    def visualize_use_case_diagram(self):

        fig, ax = plt.subplots(figsize=(14, 9))

        ax.set_xlim(0, 13)
        ax.set_ylim(0, 10)

        # System boundary
        boundary = FancyBboxPatch(
            (3, 0.6),
            7,
            8.8,
            boxstyle="round,pad=0.1",
            facecolor="white",
            edgecolor="black",
            linewidth=2
        )

        ax.add_patch(boundary)

        ax.text(
            6.5, 9.05,
            "E-Commerce System",
            ha="center",
            fontsize=13,
            fontweight="bold"
        )

        # Actor positions
        actor_y_positions = [
            7.5 - index * 2.5
            for index in range(len(self.actors))
        ]

        actor_positions = []

        for actor, y in zip(self.actors, actor_y_positions):

            x = 1.5

            actor_positions.append((x, y))

            ax.text(
                x, y,
                "O\n/|\\\n/ \\",
                ha="center",
                va="center",
                fontsize=16,
                fontweight="bold"
            )

            ax.text(
                x, y - 0.75,
                actor,
                ha="center",
                fontsize=11,
                fontweight="bold"
            )

        # Use case positions
        count = len(self.use_cases)

        use_case_positions = []

        for index, use_case in enumerate(self.use_cases):

            y = 8 - index * (
                7 / max(count, 1)
            )

            x = 6.5

            ellipse = Ellipse(
                (x, y),
                3.8,
                0.75,
                facecolor="lightyellow",
                edgecolor="black",
                linewidth=1.4
            )

            ax.add_patch(ellipse)

            ax.text(
                x, y,
                use_case,
                ha="center",
                va="center",
                fontsize=9
            )

            use_case_positions.append((x, y))

        # Connect actors to use cases
        for actor_x, actor_y in actor_positions:

            for use_x, use_y in use_case_positions:

                ax.plot(
                    [actor_x + 0.5, use_x - 1.9],
                    [actor_y, use_y],
                    color="gray",
                    linewidth=0.8,
                    zorder=0
                )

        ax.set_title(
            "AI Generated UML Use Case Diagram",
            fontsize=16,
            fontweight="bold"
        )

        ax.axis("off")
        fig.tight_layout()

        return fig

    # ======================================
    # 11. SEQUENCE DIAGRAM VISUALIZATION
    # ======================================

    def visualize_sequence_diagram(self):

        fig, ax = plt.subplots(figsize=(13, 8))

        x_positions = {
            name: index * 3
            for index, name in enumerate(self.participants)
        }

        for name, x in x_positions.items():

            box = FancyBboxPatch(
                (x - 0.7, 7.5),
                1.4, 0.7,
                boxstyle="round,pad=0.08",
                facecolor="lightblue",
                edgecolor="black"
            )

            ax.add_patch(box)

            ax.text(
                x, 7.85, name,
                ha="center",
                va="center",
                fontsize=10
            )

            ax.plot(
                [x, x],
                [0.5, 7.5],
                linestyle="--",
                color="gray"
            )

        total = len(self.sequence_flows)

        for index, (source, target, message) in enumerate(
            self.sequence_flows
        ):

            y = 6.7 - index * (
                5.5 / max(total, 1)
            )

            x1 = x_positions[source]
            x2 = x_positions[target]

            ax.annotate(
                "",
                xy=(x2, y),
                xytext=(x1, y),
                arrowprops=dict(
                    arrowstyle="->",
                    color="black",
                    linewidth=1.5
                )
            )

            ax.text(
                (x1 + x2) / 2,
                y + 0.15,
                message,
                ha="center",
                fontsize=9
            )

        ax.set_title(
            "AI Generated UML Sequence Diagram",
            fontsize=16,
            fontweight="bold"
        )

        ax.set_xlim(-1.5, 7.5)
        ax.set_ylim(0, 9)
        ax.axis("off")

        fig.tight_layout()

        return fig

    # ======================================
    # 12. REPORT GENERATION
    # ======================================

    def generate_report(self, description):

        lines = [
            "AI UML DIAGRAM GENERATOR REPORT",
            "=" * 45,
            "\nPROJECT DESCRIPTION:",
            description,
            "\n1. CLASS DIAGRAM",
            f"Total Classes: {len(self.classes)}"
        ]

        for name, details in self.classes.items():

            lines.append(f"\nClass: {name}")

            lines.append(
                "Attributes: " +
                ", ".join(details["attributes"])
            )

            lines.append(
                "Methods: " +
                ", ".join(details["methods"])
            )

        lines.append("\nRelationships:")

        for relation in self.relationships:

            lines.append(
                f"{relation['from']} -> "
                f"{relation['to']} "
                f"({relation['type']})"
            )

        lines.append("\n2. USE CASE DIAGRAM")

        lines.append(
            "Actors: " + ", ".join(self.actors)
        )

        lines.append(
            "Use Cases: " + ", ".join(self.use_cases)
        )

        lines.append("\n3. SEQUENCE DIAGRAM")

        lines.append(
            "Participants: " +
            ", ".join(self.participants)
        )

        for source, target, message in self.sequence_flows:

            lines.append(
                f"{source} -> {target}: {message}"
            )

        lines.append("\nPROJECT STATUS: Completed")

        lines.append(
            "\nNote: This is a rule-based educational prototype. "
            "Review extracted classes and relationships."
        )

        return "\n".join(lines)


# ==========================================
# 13. MAIN PROGRAM
# ==========================================

def main():

    print("=" * 60)
    print("          AI UML DIAGRAM GENERATOR")
    print("=" * 60)

    print("\nEnter your software system description.")
    print("Press Enter twice to finish:\n")

    description_lines = []

    while True:

        line = input()

        if not line.strip():

            if description_lines:
                break

            continue

        description_lines.append(line)

    if description_lines:

        description = " ".join(description_lines)

    else:

        description = (
            "This is an E-Commerce System with "
            "User, Product, Order, and Payment classes. "
            "Users can register, login, search products, "
            "add products to cart, place orders, and make payments. "
            "Admins can manage products, view orders, "
            "and generate reports."
        )

    print("\nProcessing project description...")

    generator = UMLDiagramGenerator()

    generator.generate_class_diagram(description)

    generator.generate_use_case_diagram(description)

    generator.generate_sequence_diagram(description)

    report = generator.generate_report(description)

    with open(
        "uml_report.txt",
        "w",
        encoding="utf-8"
    ) as file:

        file.write(report)

    print("\nGenerating UML diagrams...")

    # Class Diagram
    fig1 = generator.visualize_class_diagram()

    fig1.savefig(
        "class_diagram.png",
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig1)

    print("Class Diagram Generated!")

    # Use Case Diagram
    fig2 = generator.visualize_use_case_diagram()

    fig2.savefig(
        "use_case_diagram.png",
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig2)

    print("Use Case Diagram Generated!")

    # Sequence Diagram
    fig3 = generator.visualize_sequence_diagram()

    fig3.savefig(
        "sequence_diagram.png",
        dpi=200,
        bbox_inches="tight"
    )

    plt.close(fig3)

    print("Sequence Diagram Generated!")

    print("\nReport Generated Successfully!")

    print("\n" + "=" * 60)
    print("       GENERATION COMPLETED SUCCESSFULLY!")
    print("=" * 60)

    print("\nGenerated Files:")
    print("1. class_diagram.png")
    print("2. use_case_diagram.png")
    print("3. sequence_diagram.png")
    print("4. uml_report.txt")


if __name__ == "__main__":
    main()
