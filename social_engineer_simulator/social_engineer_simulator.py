import customtkinter as ctk
import random

# Extended scenario set with roles
SCENARIOS = [
    {
        "type": "Phishing Email",
        "message": "You receive an email claiming you've won a lottery. It asks for your bank details.",
        "safe": False,
        "roles": ["Employee", "Admin", "Manager"],
        "threat_level": "High",
        "explanation": "Phishing emails often lure victims with prizes and ask for sensitive information."
    },
    {
        "type": "Fake IT Support Call",
        "message": "Caller claims they're IT and asks for your password to fix an issue.",
        "safe": False,
        "roles": ["Employee", "Manager"],
        "threat_level": "High",
        "explanation": "IT will never ask for your password over phone/email."
    },
    {
        "type": "USB Drop",
        "message": "You find a USB stick in the parking lot labeled 'Employee Salaries'.",
        "safe": False,
        "roles": ["Employee", "Manager"],
        "threat_level": "Medium",
        "explanation": "Inserting unknown USBs can introduce malware."
    },
    {
        "type": "Server Config Email",
        "message": "You're an admin and get a request to change server config from a new address.",
        "safe": False,
        "roles": ["Admin"],
        "threat_level": "High",
        "explanation": "Admins must verify requests from new/unknown sources."
    },
    {
        "type": "Genuine Reset",
        "message": "You receive a valid password reset email you requested earlier.",
        "safe": True,
        "roles": ["Employee", "Admin", "Manager"],
        "threat_level": "Low",
        "explanation": "This is a safe response to a request you initiated."
    },
    {
        "type": "Internal Training Invite",
        "message": "An official company email reminds you about cybersecurity training.",
        "safe": True,
        "roles": ["Employee", "Admin", "Manager"],
        "threat_level": "Low",
        "explanation": "This is a normal internal notification."
    }
]

ROLES = ["Employee", "Admin", "Manager"]
RANKS = ["Beginner", "Aware", "Defender", "Cyber-Sentinel"]


class SocialEngineeringSimulator:
    def __init__(self, root):
        self.root = root
        self.root.title("🛡️ Social Engineering Simulator")
        self.root.geometry("820x680")
        self.root.resizable(False, False)

        ctk.set_appearance_mode("light")
        ctk.set_default_color_theme("green")

        self.score = 0
        self.total = 0
        self.timer = 15
        self.timer_id = None
        self.role = None
        self.threat_stats = {}

        self.role_frame = ctk.CTkFrame(root)
        self.role_frame.pack(pady=10)
        ctk.CTkLabel(self.role_frame, text="Select Your Role:", font=("Arial", 16)).pack(side="left", padx=10)

        for r in ROLES:
            ctk.CTkButton(self.role_frame, text=r, command=lambda role=r: self.select_role(role)).pack(side="left", padx=10)

        self.title_label = ctk.CTkLabel(root, text="🔐 Social Engineering Awareness Test", font=("Arial", 22, "bold"))
        self.title_label.pack(pady=10)

        self.timer_label = ctk.CTkLabel(root, text="", font=("Arial", 16, "bold"))
        self.timer_label.pack()

        self.scenario_frame = ctk.CTkFrame(root, width=700, height=220)
        self.scenario_frame.pack(pady=10)
        self.scenario_label = ctk.CTkLabel(self.scenario_frame, text="", wraplength=680, font=("Arial", 16))
        self.scenario_label.pack(padx=20, pady=10)
        self.threat_label = ctk.CTkLabel(self.scenario_frame, text="", font=("Arial", 14, "italic"))
        self.threat_label.pack(pady=5)

        self.button_frame = ctk.CTkFrame(root)
        self.button_frame.pack(pady=10)
        self.trust_button = ctk.CTkButton(self.button_frame, text="Trust", command=lambda: self.check_answer(True), width=150, height=40)
        self.trust_button.grid(row=0, column=0, padx=20)
        self.report_button = ctk.CTkButton(self.button_frame, text="Report", command=lambda: self.check_answer(False), width=150, height=40)
        self.report_button.grid(row=0, column=1, padx=20)

        self.status_label = ctk.CTkLabel(root, text="", font=("Arial", 16))
        self.status_label.pack(pady=10)
        self.explanation_label = ctk.CTkLabel(root, text="", wraplength=700, font=("Arial", 13, "italic"))
        self.explanation_label.pack(pady=5)
        self.score_label = ctk.CTkLabel(root, text="Score: 0/0", font=("Arial", 14))
        self.score_label.pack(pady=5)

        self.rank_label = ctk.CTkLabel(root, text="", font=("Arial", 15, "bold"))
        self.rank_label.pack(pady=5)

    def select_role(self, role):
        self.role = role
        self.role_frame.destroy()
        self.next_scenario()

    def next_scenario(self):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)
        self.timer = 15
        valid_scenarios = [s for s in SCENARIOS if self.role in s["roles"]]
        self.current = random.choice(valid_scenarios)
        self.scenario_label.configure(text=f"Scenario: {self.current['message']}")
        self.threat_label.configure(text=f"Threat Type: {self.current['type']} | Severity: {self.current['threat_level']}")
        self.status_label.configure(text="")
        self.explanation_label.configure(text="")
        self.update_timer()

    def update_timer(self):
        self.timer_label.configure(text=f"⏱️ Time Left: {self.timer}s")
        if self.timer > 0:
            self.timer -= 1
            self.timer_id = self.root.after(1000, self.update_timer)
        else:
            self.check_answer(None)

    def check_answer(self, trusted):
        if self.timer_id:
            self.root.after_cancel(self.timer_id)

        correct = (self.current["safe"] == trusted)
        type_ = self.current["type"]
        self.threat_stats.setdefault(type_, {"correct": 0, "total": 0})
        self.threat_stats[type_]["total"] += 1

        if correct:
            self.score += 1
            self.status_label.configure(text="✅ Correct! Well done!", text_color="green")
            self.threat_stats[type_]["correct"] += 1
        elif trusted is None:
            self.status_label.configure(text="⏰ Time's up! Be faster!", text_color="orange")
        else:
            self.status_label.configure(text="❌ Incorrect. Be more careful!", text_color="red")

        self.total += 1
        self.explanation_label.configure(text=f"🧠 Why? {self.current['explanation']}")
        self.update_score()
        self.root.after(2500, self.next_scenario)

    def update_score(self):
        self.score_label.configure(text=f"Score: {self.score}/{self.total}")
        ratio = self.score / self.total if self.total else 0
        if ratio < 0.4:
            rank = RANKS[0]
        elif ratio < 0.7:
            rank = RANKS[1]
        elif ratio < 0.9:
            rank = RANKS[2]
        else:
            rank = RANKS[3]
        self.rank_label.configure(text=f"🏅 Rank: {rank}")

def main():
    root = ctk.CTk()
    app = SocialEngineeringSimulator(root)
    root.mainloop()

if __name__ == "__main__":
    main()
