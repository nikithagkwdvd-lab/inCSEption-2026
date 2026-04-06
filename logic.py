import hashlib

class SchemeMatcher:
    def __init__(self):
        # The "National Scheme Library" with major Indian schemes + 1 Non-Welfare
        self.schemes = [
            {
                "name": "Ayushman Bharat PM-JAY",
                "category": "Healthcare",
                "type": "Subsidy",
                "income_limit": 250000,
                "benefit": "Health coverage up to ₹5 lakh per family per year.",
                "condition": lambda u: u.get("category") in ["SC", "ST", "BPL"],
                "reason": "Eligible due to low income or social category status."
            },
            {
                "name": "PM-Kisan Samman Nidhi",
                "category": "Agriculture",
                "type": "Subsidy",
                "income_limit": 500000,
                "benefit": "₹6000 per year income support for farmers.",
                "condition": lambda u: "Small Farmer" in u.get("roles", []),
                "reason": "Registered profile as a Small Farmer."
            },
            {
                "name": "PM-Awas Yojana (PMAY)",
                "category": "Housing",
                "type": "Subsidy",
                "income_limit": 600000,
                "benefit": "Financial assistance for housing construction.",
                "condition": lambda u: u.get("category") in ["SC", "ST", "EWS"],
                "reason": "Eligible under EWS/SC/ST category for affordable housing."
            },
            {
                "name": "Mudra Loan Yojana",
                "category": "Business Loan",
                "type": "Subsidy",
                "income_limit": 1500000,
                "benefit": "Loans up to ₹10 Lakhs for non-corporate micro-enterprises.",
                "condition": lambda u: "Entrepreneur" in u.get("roles", []) or "Business Loan" in u.get("needs", []),
                "reason": "Indicated need for a business loan or entrepreneurial role."
            },
            {
                "name": "PM-SVANidhi",
                "category": "Business Loan",
                "type": "Subsidy",
                "income_limit": 500000,
                "benefit": "Micro-credit facility for street vendors.",
                "condition": lambda u: "Street Vendor" in u.get("roles", []),
                "reason": "Registered profile role as a Street Vendor."
            },
            {
                "name": "Sukanya Samriddhi Yojana",
                "category": "Financial Security",
                "type": "Subsidy",
                "income_limit": 1000000,
                "benefit": "High interest rate savings for Girl Child education & marriage.",
                "condition": lambda u: u.get("gender") == "Female" and int(u.get("age", 100)) <= 10,
                "reason": "Eligible female child 10 years or younger."
            },
            {
                "name": "Atal Pension Yojana",
                "category": "Pension",
                "type": "Subsidy",
                "income_limit": 800000,
                "benefit": "Guaranteed pension from ₹1000 to ₹5000 for unorganized sector workers.",
                "condition": lambda u: 18 <= int(u.get("age", 0)) <= 40,
                "reason": "Eligible age group (18-40) for unorganized sector pension scheme."
            },
            {
                "name": "Post-Matric Scholarship",
                "category": "Education",
                "type": "Subsidy",
                "income_limit": 250000,
                "benefit": "Financial assistance for SC/ST/OBC students studying at post-matriculation level.",
                "condition": lambda u: "Student" in u.get("roles", []) and u.get("category") in ["SC", "ST", "OBC"],
                "reason": "Registered as SC/ST/OBC student pursuing further studies."
            },
            {
                "name": "Vidya Lakshmi Educational Loan",
                "category": "Education",
                "type": "Subsidy",
                "income_limit": 1000000,
                "benefit": "Single window for Students to access Educational Loans.",
                "condition": lambda u: "Student" in u.get("roles", []) and int(u.get("age", 0)) >= 16,
                "reason": "Registered as an eligible student older than 16 years."
            },
            {
                "name": "PM Ujjwala Yojana",
                "category": "Household",
                "type": "Subsidy",
                "income_limit": 150000,
                "benefit": "Free LPG connection for women in BPL households.",
                "condition": lambda u: u.get("gender") == "Female",
                "reason": "Eligible female applicant from a lower-income bracket."
            },
            {
                "name": "MGNREGA",
                "category": "Unemployment",
                "type": "Subsidy",
                "income_limit": 250000,
                "benefit": "100 days of guaranteed wage employment in a financial year.",
                "condition": lambda u: "Unemployed Youth" in u.get("roles", []) or "Artisan" in u.get("roles", []),
                "reason": "Eligible for rural wage employment based on stated role."
            },
            {
                "name": "Stand-Up India Scheme",
                "category": "Business Loan",
                "type": "Subsidy",
                "income_limit": 2000000,
                "benefit": "Bank loans between ₹10 lakh and ₹1 Crore for SC/ST and women entrepreneurs.",
                "condition": lambda u: "Entrepreneur" in u.get("roles", []) and (u.get("category") in ["SC", "ST"] or u.get("gender") == "Female"),
                "reason": "Eligible SC/ST or Female Entrepreneur expanding business."
            },
            {
                "name": "National Social Assistance Program (NSAP)",
                "category": "Pension",
                "type": "Subsidy",
                "income_limit": 200000,
                "benefit": "Financial assistance to the elderly, widows, and persons with disabilities.",
                "condition": lambda u: int(u.get("age", 0)) >= 60 or "Disabled (PwD)" in u.get("roles", []),
                "reason": "Eligible senior citizen or Person with Disability (PwD)."
            },
            {
                "name": "Deen Dayal Upadhyaya Grameen Kaushalya Yojana (DDU-GKY)",
                "category": "Skill Development",
                "type": "Subsidy",
                "income_limit": 200000,
                "benefit": "Placement linked skill training for rural poor youth.",
                "condition": lambda u: 15 <= int(u.get("age", 0)) <= 35,
                "reason": "Eligible age and income bracket for youth skill development."
            },
            {
                "name": "PM Kaushal Vikas Yojana (PMKVY)",
                "category": "Skill Development",
                "type": "Subsidy",
                "income_limit": 300000,
                "benefit": "Short term training and RPL for youth seeking career skills.",
                "condition": lambda u: "Unemployed Youth" in u.get("roles", []) or "Skill Development" in u.get("needs", []),
                "reason": "Indicated need for Skill Development or registered as Unemployed Youth."
            },
            {
                "name": "National Fellowship for OBC",
                "category": "Education",
                "type": "Subsidy",
                "income_limit": 600000,
                "benefit": "Financial assistance for OBC students pursuing M.Phil and Ph.D.",
                "condition": lambda u: "Student" in u.get("roles", []) and u.get("category") == "OBC",
                "reason": "Eligible OBC Student seeking advanced studies."
            },
            {
                "name": "Swachh Bharat Mission - Gramin",
                "category": "Sanitation",
                "type": "Subsidy",
                "income_limit": 300000,
                "benefit": "Financial support for individual household toilet construction.",
                "condition": lambda u: True,
                "reason": "Eligible based on low-income tier for sanitation structural assistance."
            },
            {
                "name": "Kisan Credit Card (KCC)",
                "category": "Agriculture",
                "type": "Subsidy",
                "income_limit": 800000,
                "benefit": "Short term credit limits for crops and term loans.",
                "condition": lambda u: "Small Farmer" in u.get("roles", []),
                "reason": "Registered as an active Small Farmer needing credit."
            },
            {
                "name": "Senior Citizen Savings Scheme (SCSS)",
                "category": "Financial Security",
                "type": "Subsidy",
                "income_limit": 1500000,
                "benefit": "Safe investment option with regular income for senior citizens.",
                "condition": lambda u: "Senior Citizen" in u.get("roles", []) or int(u.get("age", 0)) >= 60,
                "reason": "Eligible as a Senior Citizen."
            },
            {
                "name": "Indira Gandhi National Disability Pension Scheme",
                "category": "Pension",
                "type": "Subsidy",
                "income_limit": 100000,
                "benefit": "Monthly pension for persons with multiple or severe disabilities.",
                "condition": lambda u: "Disabled (PwD)" in u.get("roles", []),
                "reason": "Registered as a Person with Disabilities (PwD)."
            },
            {
                "name": "Digital India Skill Training",
                "category": "Skill Development",
                "type": "Non-Welfare",
                "income_limit": 9999999,
                "benefit": "Free digital literacy courses online. No financial subsidy provided.",
                "condition": lambda u: True,
                "reason": "Universal access to digital training regardless of income."
            }
        ]

    def analyze(self, user_profile):
        matches = []
        user_income = float(user_profile.get("income", 0))
        for scheme in self.schemes:
            # HARD GATE: income must not exceed limit
            if user_income > scheme.get("income_limit", float('inf')):
                continue

            try:
                if scheme["condition"](user_profile):
                    match = scheme.copy()
                    del match["condition"]
                    matches.append(match)
            except Exception as e:
                pass 

        # Trust score logic
        trust_score = 50
        if user_profile.get("otp") == "1234":
            trust_score += 20
        if user_profile.get("biometric_scanned"):
            trust_score += 20
        if user_profile.get("name") and user_profile.get("age") and user_profile.get("income") is not None:
            trust_score += 10
            
        # Fraud Detection logic
        fraud_flags = []
        roles = user_profile.get("roles", [])
        if user_income == 0 and "Entrepreneur" in roles:
            fraud_flags.append("Income Disparity: Zero income claimed but 'Entrepreneur' role selected.")
        if user_income > 2000000 and "Small Farmer" in roles:
            fraud_flags.append("High Fraud Risk: Income exceeds ₹20 Lakhs while claiming 'Small Farmer' role.")

        # Blockchain Receipt
        appoved_schemes_str = ",".join(m['name'] for m in matches)
        raw_string = f"{user_profile.get('aadhaar', '000000000000')}-{user_profile.get('name')}-{appoved_schemes_str}-{trust_score}"
        certificate_id = hashlib.sha256(raw_string.encode()).hexdigest()

        return {
            "matches": matches,
            "trust_score": min(trust_score, 100),
            "certificate_id": certificate_id,
            "fraud_flags": fraud_flags
        }
