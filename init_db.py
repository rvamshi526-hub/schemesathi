import os
import sqlite3

DATABASE_URL = os.environ.get("DATABASE_URL")
DB_NAME = "schemesathi.db"

SQLITE_SCHEMA = """
CREATE TABLE IF NOT EXISTS schemes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE,
    state TEXT NOT NULL,
    category TEXT NOT NULL,
    department TEXT NOT NULL,
    description TEXT NOT NULL,
    min_age INTEGER DEFAULT 0,
    max_age INTEGER DEFAULT 120,
    max_income INTEGER DEFAULT 9999999,
    gender TEXT DEFAULT 'All',
    caste TEXT DEFAULT 'All',
    occupation TEXT DEFAULT 'All',
    area_type TEXT DEFAULT 'All',
    pwd_only INTEGER DEFAULT 0,
    benefits TEXT,
    documents_required TEXT,
    official_url TEXT,
    last_verified TEXT DEFAULT '2026-12'
);
CREATE INDEX IF NOT EXISTS idx_schemes_state ON schemes(state);
CREATE INDEX IF NOT EXISTS idx_schemes_category ON schemes(category);
"""

PG_SCHEMA = """
CREATE TABLE IF NOT EXISTS schemes (
    id SERIAL PRIMARY KEY,
    name TEXT NOT NULL UNIQUE,
    state TEXT NOT NULL,
    category TEXT NOT NULL,
    department TEXT NOT NULL,
    description TEXT NOT NULL,
    min_age INTEGER DEFAULT 0,
    max_age INTEGER DEFAULT 120,
    max_income INTEGER DEFAULT 9999999,
    gender TEXT DEFAULT 'All',
    caste TEXT DEFAULT 'All',
    occupation TEXT DEFAULT 'All',
    area_type TEXT DEFAULT 'All',
    pwd_only INTEGER DEFAULT 0,
    benefits TEXT,
    documents_required TEXT,
    official_url TEXT,
    last_verified TEXT DEFAULT '2026-12'
);
CREATE INDEX IF NOT EXISTS idx_schemes_state ON schemes(state);
CREATE INDEX IF NOT EXISTS idx_schemes_category ON schemes(category);
"""

TELANGANA_SCHEMES = [
    # Agriculture
    (
        "Rythu Bharosa",
        "Telangana",
        "Agriculture",
        "Agriculture & Co-operation Department",
        "Investment support for eligible cultivable-land farmers across crop seasons in Telangana.",
        18, 120, 9999999, "All", "All", "Farmer", "Rural", 0,
        "Annual direct benefit support per eligible acre via DBT subject to verification.",
        "Pattadar passbook / land records, Aadhaar, bank account",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Indiramma Atmiya Bharosa",
        "Telangana",
        "Agriculture",
        "Agriculture & Rural Development",
        "Financial assistance for landless agricultural labour households in Telangana.",
        18, 120, 9999999, "All", "All", "Farmer", "Rural", 0,
        "Annual DBT financial assistance in instalments subject to Gram Sabha and verification.",
        "Aadhaar, labour/job verification, bank account",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Rythu Bima",
        "Telangana",
        "Agriculture",
        "Agriculture Department",
        "Group life insurance protection for enrolled landholding farmers.",
        18, 59, 9999999, "All", "All", "Farmer", "All", 0,
        "Life insurance coverage for nominated family members upon eligible claims.",
        "Land passbook, Aadhaar, nominee details",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Sheep and Goat Insurance Scheme",
        "Telangana",
        "Agriculture",
        "Animal Husbandry Department",
        "Livestock risk coverage for pastoralists and small livestock farmers.",
        18, 70, 500000, "All", "All", "Farmer", "Rural", 0,
        "Insurance coverage against livestock loss per notified guidelines.",
        "Livestock registration, Aadhaar, bank details",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    # Scholarships
    (
        "Telangana ePASS Post-Matric Scholarship",
        "Telangana",
        "Scholarships",
        "Social / Tribal / BC / Minority Welfare",
        "Tuition fee reimbursement and maintenance grant for eligible college students.",
        15, 35, 250000, "All", "SC,ST,BC,Minority", "Student", "All", 0,
        "Course fee reimbursement and maintenance allowance per category norms.",
        "Income certificate, caste certificate, bonafide, Aadhaar, bank passbook",
        "https://telanganaepass.cgg.gov.in",
        "2026-12",
    ),
    (
        "Mahatma Jyothiba Phule BC Overseas Vidya Nidhi (MJPOVN)",
        "Telangana",
        "Scholarships",
        "BC Welfare Department",
        "Overseas higher-education scholarship support for eligible BC students.",
        18, 35, 500000, "All", "BC", "Student", "All", 0,
        "Tuition and travel assistance for approved foreign universities per norms.",
        "Passport, admission letter, income & caste certificates, Aadhaar",
        "https://telanganaepass.cgg.gov.in",
        "2026-12",
    ),
    (
        "CM Overseas Scholarship for Minorities",
        "Telangana",
        "Scholarships",
        "Minorities Welfare Department",
        "Higher-education overseas grant for eligible minority students domiciled in Telangana.",
        18, 35, 500000, "All", "Minority", "Student", "All", 0,
        "Overseas study grant subject to eligibility and sanction rules.",
        "Minority certificate, income proof, admission letter, Aadhaar",
        "https://telanganaepass.cgg.gov.in",
        "2026-12",
    ),
    (
        "Rajiv Gandhi Civils Abhayahastham",
        "Telangana",
        "Scholarships",
        "Youth & Welfare Initiatives",
        "Coaching and preparation support for civil services aspirants from Telangana.",
        20, 38, 9999999, "All", "All", "Student", "All", 0,
        "Structured guidance and financial/coaching assistance for eligible aspirants.",
        "Exam proof, domicile/Aadhaar, bank details",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    # Marriage
    (
        "Kalyana Lakshmi Pathakam",
        "Telangana",
        "Marriage",
        "SC / ST / EBC Welfare",
        "One-time marriage financial assistance for brides from eligible SC, ST, and EBC families.",
        18, 60, 200000, "Female", "SC,ST", "All", "All", 0,
        "One-time DBT marriage grant credited after verification.",
        "Age proof, income & caste certificates, wedding card, Aadhaar",
        "https://telanganaepass.cgg.gov.in",
        "2026-12",
    ),
    (
        "Shaadi Mubarak",
        "Telangana",
        "Marriage",
        "Minorities Welfare Department",
        "One-time marriage financial assistance for brides from eligible Minority families.",
        18, 60, 200000, "Female", "Minority", "All", "All", 0,
        "One-time DBT marriage grant credited after verification.",
        "Age proof, income & minority certificates, marriage proof, Aadhaar",
        "https://telanganaepass.cgg.gov.in",
        "2026-12",
    ),
    # Women Welfare
    (
        "Mahalakshmi Scheme",
        "Telangana",
        "Women Welfare",
        "Women & Child Welfare / TGSRTC",
        "Free TGSRTC bus travel and notified household assistance components for women.",
        0, 120, 9999999, "Female", "All", "All", "All", 0,
        "Free eligible bus travel and notified household support benefits.",
        "Aadhaar / domicile proof, Food Security card (for household components)",
        "https://tgsrtc.telangana.gov.in",
        "2026-12",
    ),
    (
        "Indiramma Minority Mahila Yojana",
        "Telangana",
        "Women Welfare",
        "Minorities Welfare Department",
        "Livelihood and economic empowerment support for eligible women.",
        18, 60, 500000, "Female", "Minority", "All", "All", 0,
        "Skill and enterprise support per notified guidelines.",
        "Aadhaar, minority/income proof, bank account",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    # Housing & Energy
    (
        "Indiramma Indlu",
        "Telangana",
        "Housing & Energy",
        "Housing Department",
        "Stage-wise financial assistance for permanent house construction for eligible families.",
        18, 120, 500000, "All", "All", "All", "All", 0,
        "Phased DBT assistance for eligible house construction categories.",
        "Food Security card, Aadhaar, land/plot proof (where applicable)",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Gruha Jyothi",
        "Telangana",
        "Housing & Energy",
        "Energy Department",
        "Monthly domestic electricity relief up to notified consumption limits.",
        18, 120, 9999999, "All", "All", "All", "All", 0,
        "Zero-bill electricity relief up to eligible monthly consumption slabs.",
        "Electricity consumer number, Aadhaar, Food Security card",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    # Healthcare
    (
        "Rajiv Aarogyasri",
        "Telangana",
        "Healthcare",
        "Health, Medical & Family Welfare",
        "Cashless hospitalization and surgical coverage at empanelled network hospitals.",
        0, 120, 500000, "All", "All", "All", "All", 0,
        "Cashless family medical coverage per notified packages.",
        "Food Security / health card, Aadhaar",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Arogya Lakshmi & MCH Kit",
        "Telangana",
        "Healthcare",
        "Women & Child / Health Department",
        "Nutritional meals and maternal/child care kits for expectant/new mothers and infants.",
        18, 45, 9999999, "Female", "All", "All", "All", 0,
        "Supplementary nutrition and post-delivery care kit.",
        "MCP card, Aadhaar, Anganwadi registration",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Aarogya Mahila Clinics",
        "Telangana",
        "Healthcare",
        "Health Department",
        "Dedicated weekly women's diagnostic and specialist screening clinics.",
        15, 120, 9999999, "Female", "All", "All", "All", 0,
        "Free screening, diagnostics, and medicines on notified clinic days.",
        "Aadhaar / clinic registration",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    # Social Security & Pensions
    (
        "Cheyutha (Aasara) Social Security Pension",
        "Telangana",
        "Social Security & Pensions",
        "Panchayat Raj & Rural Development",
        "Monthly pension support for senior citizens, widows, weavers, toddy tappers, and PwD.",
        0, 120, 200000, "All", "All", "All", "All", 0,
        "Monthly DBT pension subject to active category norms.",
        "Aadhaar, age/widow/disability certificate, bank passbook",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Divyangula (PwD) Welfare Support",
        "Telangana",
        "Social Security & Pensions",
        "Department for Empowerment of Persons with Disabilities",
        "Targeted pension, aids, and welfare assistance for Persons with Disabilities.",
        0, 120, 9999999, "All", "All", "All", "All", 1,
        "Disability pension and assistive device support upon medical certification.",
        "Disability certificate, Aadhaar, bank account",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    # Employment & Business
    (
        "Rajiv Yuva Vikasam",
        "Telangana",
        "Employment & Business",
        "Youth & Welfare Departments",
        "Self-employment and entrepreneurship support with subsidized credit slabs.",
        21, 45, 500000, "All", "SC,ST,BC,Minority", "All", "All", 0,
        "Bank-linked loan and subsidy assistance per notified slabs.",
        "Aadhaar, caste & income certificates, project/bank details",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "Dalit Bandhu",
        "Telangana",
        "Employment & Business",
        "SC Development Department",
        "Livelihood and enterprise support targeted at eligible SC households.",
        18, 60, 9999999, "All", "SC", "All", "All", 0,
        "Direct livelihood/unit grant subject to department selection.",
        "SC certificate, Aadhaar, bank account",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    (
        "T-IDEA & T-PRIDE MSME Support",
        "Telangana",
        "Employment & Business",
        "Industries & Commerce Department",
        "Capital subsidy and incentives for eligible MSMEs and SC/ST entrepreneurs.",
        18, 70, 9999999, "All", "SC,ST,BC", "All", "All", 0,
        "Investment subsidies and reimbursement incentives per industrial policy.",
        "Enterprise registration, project report, tax/bank filings",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
    # Insurance & Safety
    (
        "Gig Workers Social Security & Welfare",
        "Telangana",
        "Insurance & Safety",
        "Labour Department",
        "Social security and welfare coverage framework for platform and delivery workers.",
        18, 65, 9999999, "All", "All", "All", "Urban", 0,
        "Accident and welfare protection under state gig-worker guidelines.",
        "Platform ID/proof, Aadhaar, bank details",
        "https://www.telangana.gov.in",
        "2026-12",
    ),
]


def init_db():
    if DATABASE_URL:
        import psycopg2

        conn = psycopg2.connect(DATABASE_URL)
        cursor = conn.cursor()
        cursor.execute(PG_SCHEMA)
        cursor.executemany(
            """
            INSERT INTO schemes (
                name, state, category, department, description,
                min_age, max_age, max_income,
                gender, caste, occupation, area_type,
                pwd_only, benefits, documents_required, official_url, last_verified
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (name) DO NOTHING
            """,
            TELANGANA_SCHEMES,
        )
        conn.commit()
        cursor.close()
        conn.close()
        print("PostgreSQL (RDS) initialized with Telangana schemes.")
    else:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.executescript(SQLITE_SCHEMA)
        cursor.executemany(
            """
            INSERT OR IGNORE INTO schemes (
                name, state, category, department, description,
                min_age, max_age, max_income,
                gender, caste, occupation, area_type,
                pwd_only, benefits, documents_required, official_url, last_verified
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            TELANGANA_SCHEMES,
        )
        conn.commit()
        conn.close()
        print(f"SQLite '{DB_NAME}' initialized with Telangana schemes.")


if __name__ == "__main__":
    init_db()